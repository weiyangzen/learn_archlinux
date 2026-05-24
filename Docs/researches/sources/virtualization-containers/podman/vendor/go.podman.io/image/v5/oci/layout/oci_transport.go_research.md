# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/layout/oci_transport.go

Source group: `group-035698-d6e93af0dec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/layout/oci_delete.go`
- **Purpose**: Implements OCI-layout image deletion by removing the target descriptor from `index.json` and deleting blob files that become unreferenced.
- **Important symbols/config**:
  - `DeleteImage`: orchestration entrypoint.
  - `countBlobsForDescriptor` / `countBlobsReferencedByIndex`: recursive usage counting over manifests/indexes.
  - `getBlobsToDelete`: set-difference logic (`root usage - deleted-image usage == 0`).
  - `deleteBlobs`: intentionally deletes only local blobs (`blobPath(..., "")`) even when shared blob dir is configured.
  - `saveJSON`: rewrites JSON while preserving file mode.
  - Uses `SystemContext.OCISharedBlobDirPath` for read-side accounting.
- **Dependencies**: OCI descriptor/index types, `go-digest`, internal generic `set`, filesystem APIs, `slices.Delete`, `logrus`.
- **Integration role**: Cleanup counterpart to writer logic in `oci_dest.go`; keeps `index.json` authoritative and avoids removing shared-directory blobs.
- **Risks**:
  - No transactional delete; blobs can be deleted before index update, or vice versa on failure.
  - `deleteReferenceFromIndex` depends on stable descriptor index from earlier read; concurrent writers can race.
  - Unsupported descriptor media types fail deletion.
- **Study notes**:
  - Shared blob dir policy is conservative by design: count for safety, do not physically remove from shared store.
  - Blob reachability is computed from root index, so multi-image dedupe is preserved.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/layout/oci_dest.go`
- **Purpose**: OCI layout destination implementation for writing blobs/manifests and committing `oci-layout` + `index.json`.
- **Important symbols/config**:
  - `newImageDestination`: initializes index (existing or new), destination capabilities, and required directories.
  - `PutBlobWithOptions`: temp-file write + digest verification + atomic rename-ish placement.
  - `blobFileSyncAndRename`: `Sync`, non-Windows `Chmod(0644)`, ensure parent dir, close-before-rename for Windows compatibility.
  - `TryReusingBlobWithOptions`: fast path if digest already exists.
  - `PutManifest`: stores manifest by digest and updates in-memory index unless writing a specific `instanceDigest`.
  - `addManifest`: handles ref-name conflict cleanup and digest replacement/append semantics.
  - `CommitWithOptions`: persists `oci-layout` then `index.json`; no transaction.
  - `PutBlobFromLocalFile`: reflink-or-copy local file, hash, then move into blob store.
  - Config knob: `SystemContext.OCIAcceptUncompressedLayers` affects `DesiredLayerCompression`.
- **Dependencies**: internal destination interfaces/stubs, manifest helpers, digest helpers, `fileutils.ReflinkOrCopy`, OCI spec structs.
- **Integration role**: Primary write path used by copy/push flows targeting `oci:` transport; produces on-disk format consumed by `oci_src.go`.
- **Risks**:
  - Explicit TODO: long blob copy not cancellable via `ctx`.
  - Commit is non-transactional; partial state possible if failure between file writes.
  - `indexExists` treats unexpected stat errors as “exists,” potentially masking FS issues.
- **Study notes**:
  - Naming semantics in `addManifest` are subtle: annotation conflicts are cleared on older entries.
  - Reuse path requires digest presence and option compatibility via `impl.OriginalCandidateMatchesTryReusingBlobOptions`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/layout/oci_src.go`
- **Purpose**: OCI layout source implementation for reading manifests/blobs, including optional external blob URL fetch.
- **Important symbols/config**:
  - `newImageSource`: builds HTTP client transport with TLS defaults and optional `SystemContext` cert/insecure controls.
  - `GetManifest`: loads manifest bytes from blob path selected by primary descriptor or instance digest.
  - `GetBlob`: tries `info.URLs` via HTTP(S) first, then local blob path fallback.
  - `getExternalBlob`: accepts only `http/https`; skips unsupported URL schemes.
  - `GetLocalBlobPath`: typed helper exposing verified local blob path.
  - Uses `SystemContext.OCISharedBlobDirPath`, `OCICertPath`, `OCIInsecureSkipTLSVerify`, and possibly `BaseTLSConfig`.
- **Dependencies**: TLS config helpers, HTTP client, OCI descriptor/index types, manifest MIME guessing, fileutils existence checks.
- **Integration role**: Read path for `oci:` transport; feeds copy/pull logic with manifest and layer data from local layout or external URLs.
- **Risks**:
  - External URL fetching has no digest verification at fetch point here; integrity depends on upper-layer verification.
  - Error accumulation in `getExternalBlob` may be verbose/opaque in multi-URL failure chains.
  - Local file reads are immediate and non-retry; transient FS errors bubble directly.
- **Study notes**:
  - MIME type may come from descriptor metadata; otherwise guessed from manifest bytes.
  - `Close()` explicitly drains idle HTTP connections.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/layout/oci_transport.go`
- **Purpose**: Defines `oci` transport, reference parsing/validation, policy scope behavior, and core path/descriptor resolution.
- **Important symbols/config**:
  - `Transport` registration in `init()`.
  - `ociReference` fields: `dir`, `resolvedDir`, `image`, `sourceIndex`.
  - `ParseReference`/`newReference`: parse + validate OCI path/name/index constraints.
  - `StringWithinTransport`: emits `dir:image` or `dir:@index`.
  - `PolicyConfigurationIdentity`/`Namespaces`: policy lookup anchored on resolved directory hierarchy.
  - `getManifestDescriptor`: selection logic for source index, named image annotation, or single-manifest fallback.
  - Errors: `ErrMoreThanOneImage`, `ImageNotFoundError`.
  - `blobPath`: routes to shared blob dir or local `blobs/`, validates digest.
- **Dependencies**: OCI internal parser/validators, policy scope validator, digest library, OCI spec types, manifest MIME constants (OCI + Docker schema2/list), transport registry.
- **Integration role**: Central contract binding parse/select semantics used by source/destination/delete/list helpers.
- **Risks**:
  - Descriptor selection is index-driven and can race with concurrent index mutations.
  - Empty-image source requires exactly one manifest; multi-entry layouts demand explicit disambiguation.
  - Policy identity intentionally ignores `image`, which reduces granularity.
- **Study notes**:
  - Allows Docker schema2/list MIME matches for named lookup compatibility.
  - `parseJSON` is generic and reused by index/manifest parsing.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/layout/reader.go`
- **Purpose**: Stateless listing utility that enumerates references from OCI `index.json`.
- **Important symbols/config**:
  - `ListResult`: couples `types.ImageReference` with descriptor.
  - `List(dir)`: reads/unmarshals `index.json`, then builds refs using:
    - annotation name when `image.ref.name` exists
    - numeric source index when annotation missing
- **Dependencies**: OCI spec index/annotation constants, `newReference`, filesystem read + JSON unmarshal.
- **Integration role**: Discovery helper for callers needing all manifest entries and resolvable refs.
- **Risks**:
  - Fails hard on first invalid reference or malformed index; no partial-result mode.
  - Variable shadowing (`index := -1` inside loop) is harmless but readability risk.
- **Study notes**:
  - Behavior aligns with transport selection rules: unnamed entries are addressable by `@index`.


