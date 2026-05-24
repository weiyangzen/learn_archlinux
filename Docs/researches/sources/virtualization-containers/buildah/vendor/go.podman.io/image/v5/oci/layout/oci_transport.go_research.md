# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/layout/oci_transport.go

Source group: `group-027977-a1446ee89ac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/layout/oci_delete.go`

**Purpose**
Implements delete semantics for an OCI layout reference: remove index entry and remove blob files that become unreferenced by the root `index.json`.

**Important symbols / configuration**
- `DeleteImage(ctx, sys)`: orchestration entrypoint.
- `countBlobsForDescriptor`, `countBlobsReferencedByIndex`: recursive usage accounting for manifest/index trees.
- `getBlobsToDelete`: compares usage in full root index vs target image subtree.
- `deleteBlobs`: intentionally deletes only from local `blobs/` even when shared blob dir is configured.
- `saveJSON`: rewrites JSON preserving prior file mode.
- `SystemContext.OCISharedBlobDirPath`: affects read-side blob resolution and delete policy.

**Dependencies**
- OCI types/digests: `opencontainers/image-spec`, `opencontainers/go-digest`.
- Internal generic set: `go.podman.io/image/v5/internal/set`.
- Logging: `logrus`.
- Filesystem APIs: `os`, `io/fs`, `slices`.

**Integration role**
Works with `ociReference` helpers (`getManifestDescriptor`, `getIndex`, `blobPath`, `indexPath`) to provide transport-level image deletion while avoiding shared-blob corruption.

**Risks**
- Not transactional: blob deletes happen before index update; failure can leave partial state.
- Unsupported descriptor media types fail delete path.
- Shared blob mode deliberately conservative; can leave garbage in shared store.
- No explicit locking; concurrent writers/deleters can race.
- `saveJSON` truncates/rewrite in place (no temp+atomic rename).

**Study notes**
Deletion safety is based on reference counting across root index, not filesystem scan. Shared blob behavior is intentionally asymmetric: count from shared path, delete only local path.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/layout/oci_dest.go`

**Purpose**
Implements OCI layout destination (writer): put blobs/manifests, update in-memory index, and commit `oci-layout` + `index.json`.

**Important symbols / configuration**
- `newImageDestination`: loads existing index or initializes OCI index; validates destination ref shape.
- `PutBlobWithOptions`: streams blob to temp file, verifies size/digest, then sync+rename.
- `blobFileSyncAndRename`: fsync/chmod/rename workflow; Windows-aware close-before-rename.
- `TryReusingBlobWithOptions`: local/shared path existence probe for dedupe.
- `PutManifest`: writes manifest blob and updates index unless `instanceDigest` overwrite mode.
- `addManifest`: deconflicts `org.opencontainers.image.ref.name` and digest duplicates.
- `CommitWithOptions`: persists `oci-layout` and `index.json`.
- `PutBlobFromLocalFile`: reflink-or-copy optimization path.
- `SystemContext` knobs:
  - `OCISharedBlobDirPath`
  - `OCIAcceptUncompressedLayers` (sets desired compression behavior)

**Dependencies**
- Internal destination framework: `impl`, `stubs`, `private`.
- Manifest/digest utilities: `internal/manifest`, `putblobdigest`, OCI spec packages.
- Storage utils: `fileutils` (existence checks, reflink/copy).
- Stdlib fs/path/runtime logic.

**Integration role**
This is the write-side implementation of the `oci` transport used by copy/push flows in containers/image-compatible code. It shares path conventions with `ociReference` and commit format read by source/list/delete code.

**Risks**
- Commit not transactional across blobs/layout/index files.
- `indexExists` is intentionally opinionated: unexpected `Exists` errors treated as “exists”.
- Potential stale index races under concurrent writers.
- `os.WriteFile`/rewrite without atomic temp swap for `index.json`.
- Blob write copy path comments note lack of cancellation during long copy.

**Study notes**
Design favors content-addressed blob immutability with temp-file-to-rename semantics. Index mutation logic is subtle around name annotation reassignment and digest dedup.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/layout/oci_src.go`

**Purpose**
Implements OCI layout source (reader): resolve selected descriptor, read manifests/blobs locally, optionally fetch external layer URLs over HTTP(S).

**Important symbols / configuration**
- `newImageSource`: builds HTTP client transport and selects descriptor via reference.
- `GetManifest`: reads manifest blob by digest; MIME from descriptor or guessed.
- `GetBlob`: tries external URLs first (`info.URLs`), then local/shared blob path.
- `getExternalBlob`: only supports `http`/`https`, requires `200 OK`, returns first success.
- `GetLocalBlobPath`: helper exposing validated local path.
- TLS/system settings used:
  - `SystemContext.BaseTLSConfig`
  - `SystemContext.OCICertPath`
  - `SystemContext.OCIInsecureSkipTLSVerify`
  - `SystemContext.OCISharedBlobDirPath`
- Custom error: `ImageNotFoundError` (used by descriptor resolution in transport file).

**Dependencies**
- TLS/client config: `tlsconfig`, `tlsclientconfig`.
- Internal source framework: `impl`, `stubs`, `private`.
- Manifest MIME guessing utility.
- `fileutils.Exists` for path validation.

**Integration role**
Read-side counterpart to destination: consumes blobs/index produced by OCI layout and integrates with generic image copy/pull pipeline interfaces.

**Risks**
- External blob fetch does not validate digest at fetch stage here (caller path must ensure integrity).
- Only `Content-Length` parsing for size; may be absent/incorrect (`-1` fallback).
- No retry/backoff logic beyond iterating provided URLs.
- Local file and network operations are non-transactional and concurrency-uncoordinated.

**Study notes**
Source object keeps both chosen descriptor and full index to support instance-digest manifest retrieval and MIME lookup. External URL support is strictly opportunistic fallback.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/layout/oci_transport.go`

**Purpose**
Defines the `oci` transport, reference parsing/validation, policy identity/namespaces, descriptor selection logic, and common path/JSON helpers.

**Important symbols / configuration**
- `Transport` registration in `init()`.
- Errors:
  - `ErrMoreThanOneImage` for ambiguous unnamed source selection.
  - `ImageNotFoundError` consumed when named ref missing.
- `ociReference` fields:
  - `dir`, `resolvedDir`
  - `image` (annotation-based selector)
  - `sourceIndex` (explicit index selector)
- Constructors/parsers: `ParseReference`, `newReference`, `NewReference`, `NewIndexReference`.
- `getManifestDescriptor`: core selection logic with media type gating.
- Policy scope methods: `PolicyConfigurationIdentity`, `PolicyConfigurationNamespaces`.
- Path helpers: `ociLayoutPath`, `indexPath`, `blobPath`.
- JSON helpers: `parseJSON`, `parseIndex`, `getIndex`.

**Dependencies**
- Transport/policy plumbing: `transports`, `internal.ValidateScope`.
- Reference/path validation: `oci/internal`, `explicitfilepath`.
- Manifest media constants: OCI + Docker schema2/list.
- Core image open path: `image.FromReference`.

**Integration role**
Central glue for all other layout files: creates source/destination instances, resolves the active manifest descriptor, and provides canonical path construction.

**Risks**
- Selection ambiguity when no `image`/`sourceIndex` and multiple manifests.
- Relies on mutable filesystem state (`dir` vs `resolvedDir`) with known race caveats in comments.
- Media-type allowlist in descriptor selection may reject otherwise present entries.
- JSON decode assumes file validity; malformed `index.json` hard-fails.

**Study notes**
Reference semantics are intentionally user-intent preserving (`dir`) while policy identity uses canonicalized `resolvedDir`. `blobPath` enforces digest validation before path construction.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/layout/reader.go`

**Purpose**
Provides stateless listing utility for OCI layout contents (`List(dir)`), returning references plus descriptors.

**Important symbols / configuration**
- `ListResult`:
  - `Reference types.ImageReference`
  - `ManifestDescriptor imgspecv1.Descriptor`
- `List(dir)`:
  - Reads `index.json`
  - Builds per-manifest reference:
    - If `image.ref.name` present: named reference
    - Else: index-based reference (`sourceIndex = manifestIndex`)

**Dependencies**
- `imgspecv1` for OCI constants/types.
- `newReference` from transport logic.

**Integration role**
Convenience discovery API, likely used by callers that need to enumerate available images before selecting one for copy/pull.

**Risks**
- Entire list fails on first bad manifest reference construction.
- No filtering/validation beyond JSON decode and reference creation.
- Assumes `index.json` presence and structure.

**Study notes**
Unnamed manifests are intentionally addressable via numeric index, matching transport support for `@<index>` selectors.

