# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/layout/oci_transport.go

Source group: `group-037508-a9b7e2c0d7f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/layout/oci_delete.go`

- **Purpose**
  - Implements OCI-layout image deletion: resolve target descriptor, compute blob reachability/usage, delete safe local blobs, then remove manifest entry from `index.json`.

- **Important symbols / behavior**
  - `DeleteImage`: orchestration entrypoint; respects `SystemContext.OCISharedBlobDirPath` for counting, but not for physical blob deletion.
  - `countBlobsForDescriptor` / `countBlobsReferencedByIndex`: recursive usage counting across manifest/index trees; includes descriptor itself for manifest roots.
  - `getBlobsToDelete`: compares per-image usage vs total root-index usage; only deletes digests whose post-removal usage is `0`.
  - `deleteBlobs`: intentionally hard-codes local blob dir (`blobPath(..., "")`) to avoid unsafe deletion in shared blob stores.
  - `deleteReferenceFromIndex`: removes descriptor by slice index.
  - `saveJSON`: preserves existing file mode when rewriting JSON.

- **Dependencies**
  - OCI spec structs (`imgspecv1`), digest type (`go-digest`), internal generic set (`internal/set`), `logrus`, filesystem APIs.

- **Integration role**
  - Complements transport source/destination by providing cleanup semantics for OCI layout references without global GC infrastructure.

- **Risks / caveats**
  - Shared blob dirs are never deleted from; can leave orphaned shared blobs (intentional safety tradeoff).
  - Non-transactional flow: blobs may be removed before index rewrite; failure between steps can leave inconsistent layout.
  - Unsupported descriptor media types fail deletion.
  - No locking; concurrent writers/deleters can race.

- **Study notes**
  - Blob GC is reference-count-like but scoped to current `index.json`.
  - Deletion logic is conservative around shared storage; understand this before adding “full GC” behavior.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/layout/oci_dest.go`

- **Purpose**
  - OCI layout write path (`ImageDestination`): create/initialize layout, write blobs/manifests, update in-memory index, commit `oci-layout` + `index.json`.

- **Important symbols / configuration**
  - `newImageDestination`:
    - Rejects `ref.sourceIndex` for destinations.
    - Loads existing index or initializes new OCI index.
    - Configures supported MIME types (manifest + index), compression policy via `OCIAcceptUncompressedLayers`, and shared blob dir via `OCISharedBlobDirPath`.
  - `PutBlobWithOptions`: streams into temp file, computes/validates digest+size, sync/chmod/rename into blob path.
  - `blobFileSyncAndRename`: fsync + Windows-safe close-before-rename + optional chmod on non-Windows.
  - `TryReusingBlobWithOptions`: checks existing blob presence/size.
  - `PutManifest`: writes manifest blob; for top-level writes, creates descriptor and `addManifest`.
  - `addManifest`: resolves name conflicts (`AnnotationRefName`), replaces same-digest unnamed entries, otherwise appends clone.
  - `CommitWithOptions`: persists `oci-layout` and current `index`.
  - `PutBlobFromLocalFile`: reflink-or-copy helper, then digest+rename.

- **Dependencies**
  - Internal destination framework (`impl`, `stubs`, `private`), manifest helpers, digest utilities, storage `fileutils`, OCI spec types.

- **Integration role**
  - Primary sink for copy/push flows into OCI directory transport; interoperates with source/delete via common path/index conventions.

- **Risks / caveats**
  - No transactional commit: partial artifacts can exist on failures.
  - `indexExists` treats unexpected stat errors as “exists”; can defer errors to later parse/write stages.
  - MIME type in `PutManifest` guessed from bytes when not explicitly known.
  - No directory/file locking under concurrent writers.

- **Study notes**
  - Good example of cross-platform file finalization pattern (temp + sync + close + rename).
  - Descriptor/index mutation rules are subtle; especially named reference conflict handling.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/layout/oci_src.go`

- **Purpose**
  - OCI layout read path (`ImageSource`): load selected descriptor/index, fetch manifests/blobs from local layout or external URLs.

- **Important symbols / configuration**
  - `newImageSource`:
    - Builds HTTP transport with TLS defaults; optionally clones `BaseTLSConfig`.
    - Applies OCI cert path and insecure toggle (`OCICertPath`, `OCIInsecureSkipTLSVerify`).
    - Selects descriptor via `ref.getManifestDescriptor`; caches index.
    - Reads shared blob directory from `OCISharedBlobDirPath`.
  - `GetManifest`: resolves digest from primary descriptor or instance digest; reads manifest blob and infers MIME when missing.
  - `GetBlob`: prefers `info.URLs` via `getExternalBlob`, falls back to local blob path.
  - `getExternalBlob`: only supports `http/https`; tries each URL until success (`200 OK`), returns wrapped failure context.
  - `GetLocalBlobPath`: helper returning validated filesystem path for direct read-only access.

- **Dependencies**
  - HTTP/TLS stack, docker TLS defaults (`go-connections/tlsconfig`), podman tls helpers, manifest MIME guesser, storage `fileutils`.

- **Integration role**
  - Source side for copy/pull from OCI layout, including optional foreign-layer URL retrieval.

- **Risks / caveats**
  - External blobs are trusted by URL availability/status; digest verification is not done here (expected upstream/caller validation path).
  - Supported external URL schemes limited to HTTP(S); others silently skipped.
  - `Content-Length` parse failures produce `-1` size.
  - No thread-safe blob reads (`HasThreadSafeGetBlob: false`).

- **Study notes**
  - TLS policy is intentionally tuned to match go-connections cipher defaults while otherwise staying close to Go defaults.
  - Distinguish transport-layer fetch success from content-integrity verification responsibility.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/layout/oci_transport.go`

- **Purpose**
  - Defines OCI transport and reference model: parsing, validation, policy identity/namespaces, manifest descriptor selection, and path helpers.

- **Important symbols / behavior**
  - `Transport` (`ociTransport`) registered in `init`.
  - `ociReference` fields:
    - `dir` (user-intent path) vs `resolvedDir` (canonical for policy scope),
    - `image` (annotation name selector),
    - `sourceIndex` (explicit manifest index selector, source-only).
  - `ParseReference` / `newReference`: parse + validate path/image/index constraints.
  - `StringWithinTransport`: serializes as `dir:image` or `dir:@index`.
  - Policy methods:
    - `PolicyConfigurationIdentity` uses `resolvedDir` only (not image name).
    - `PolicyConfigurationNamespaces` walks parent paths for fallback scopes.
  - `getManifestDescriptor` selection logic:
    - by `sourceIndex`,
    - by `image` annotation with allowed MIME types,
    - default single-manifest case,
    - errors: `ErrMoreThanOneImage`, `ImageNotFoundError`, unsupported MIME matches.
  - Helpers: `blobPath`, `indexPath`, `ociLayoutPath`, generic `parseJSON`.

- **Dependencies**
  - OCI internal parse/validate helpers, explicit path resolver, manifest constants, transport registry, policy validation.

- **Integration role**
  - Central contract tying source/destination/delete/reader behavior together through consistent reference semantics and descriptor resolution.

- **Risks / caveats**
  - Reference semantics depend on mutable filesystem state; no strong defense against concurrent hostile FS changes.
  - `PolicyConfigurationIdentity` intentionally coarse (directory-level), reducing per-image granularity.
  - Ambiguous multi-image layouts require explicit image/index selection.

- **Study notes**
  - This file is the semantic core: most edge-case behavior across other files comes from `ociReference` and `getManifestDescriptor`.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/layout/reader.go`

- **Purpose**
  - Lightweight listing utility for OCI layout contents (`List`), returning references plus corresponding manifest descriptors.

- **Important symbols / behavior**
  - `ListResult`: carries `types.ImageReference` + `imgspecv1.Descriptor`.
  - `List(dir)`:
    - Reads/parses `index.json`.
    - For each manifest:
      - if `AnnotationRefName` exists, builds named reference (`sourceIndex=-1`);
      - otherwise builds index-based reference (`sourceIndex=manifestIndex`).
    - Returns all entries in manifest order.

- **Dependencies**
  - OCI index schema (`imgspecv1`), `newReference`, stdlib JSON/filepath.

- **Integration role**
  - Discovery/enumeration path used to inspect available images in a layout before selecting one for source operations.

- **Risks / caveats**
  - Any malformed manifest annotation/path validation failure aborts the full listing.
  - Relies on `index.json` correctness; no fallback recovery.

- **Study notes**
  - The name-vs-index reference choice mirrors transport resolution rules and avoids ambiguity for unnamed entries.

