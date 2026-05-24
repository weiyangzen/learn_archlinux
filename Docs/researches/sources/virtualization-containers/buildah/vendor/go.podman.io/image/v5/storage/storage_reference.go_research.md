# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/storage/storage_reference.go

Source group: `group-028001-7baf55436b6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/storage/storage_dest.go`
- **Purpose:** Main `ImageDestination` implementation for writing images into `containers-storage`, including blob ingest, layer reuse, partial pulls, and final image commit.
- **Important symbols/config:**
  - `storageImageDestination` and `storageImageDestinationLockProtected` hold commit state, layer identity maps, temp-file cache, and concurrency-protected mutable fields.
  - `PutBlobWithOptions`, `PutBlobPartial`, `TryReusingBlobWithOptions` are the three primary ingestion/reuse paths.
  - `queueOrCommit` + `commitLayer` enforce ordered layer commits with a single active committer while allowing concurrent blob uploads.
  - `trustedLayerIdentityDataLocked` centralizes trusted layer identity selection (`DiffID` vs `TOC` vs blob digest) to avoid inconsistent map interpretation.
  - `computeID` preserves traditional image IDs unless TOC-based layer identity was used; then salts ID input with TOC usage to avoid ambiguous reuse.
- **Dependencies:** Heavy coupling to `go.podman.io/storage` (layer/image CRUD), `chunked` partial-pull APIs, manifest parsing/types, blob cache interfaces, and signature helpers.
- **Integration role:** This is the storage-side sink used by copy/pull flows; it converts streamed blobs/manifests/signatures into durable storage layers + image metadata.
- **Risks:**
  - High concurrency complexity (lock boundaries + “single committer” guarantee) is correctness-critical.
  - Security-sensitive identity logic mixes trusted/untrusted digest sources; misuse outside helper paths can reintroduce TOC/blob ambiguity.
  - Multiple TODOs note missing context cancellation for long I/O (`io.Copy`, decompression, PutLayer path).
  - Duplicate-image update path overwrites big data/signature blobs rather than merging.
- **Study notes:** Trace one end-to-end path: `PutBlob( layer ) -> queueOrCommit -> commitLayer -> createNewLayer -> CommitWithOptions`. Then separately trace TOC/partial path (`PutBlobPartial`) and compare identity checks.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/storage/storage_image.go`
- **Purpose:** Small shared helpers for storage image metadata/keying and creation of `types.ImageCloser` with precomputed size.
- **Important symbols/config:**
  - `manifestBigDataKey(digest)` and `signatureBigDataKey(digest)` define deterministic storage keys with digest validation.
  - `storageImageMetadata` stores signature slice lengths for decoding concatenated signature blobs.
  - `storageImageCloser` wraps image + cached `Size()`.
  - `newImage` builds source, converts to high-level image object, then computes size via source traversal.
- **Dependencies:** `storage_src` (`newImageSource/getSize`), internal `image.FromSource`, `storage` constants.
- **Integration role:** Utility layer shared by source/destination for key conventions and metadata schema consistency.
- **Risks:** Key format compatibility is critical; changing prefixes or metadata JSON fields can break backward reads.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/storage/storage_reference.go`
- **Purpose:** Reference model and resolver for storage transport (`name`, `digest`, `ID`) with policy namespace generation.
- **Important symbols/config:**
  - `storageReference{transport,named,id}`; `newReference` validates invariants (must have name or ID; non-name-only references).
  - `resolveImage` handles multiple resolution strategies: exact name, digest-based image search constrained by repo name, ID fallback.
  - `multiArchImageMatchesSystemContext` handles digest references that point to manifest lists by selecting instance matching `SystemContext`.
  - `PolicyConfigurationIdentity` / `PolicyConfigurationNamespaces` build policy scopes from store location + repo hierarchy.
- **Dependencies:** Docker reference parsing, manifest list selection, storage image lookups.
- **Integration role:** Stable identity anchor for source/destination operations; also used to “freeze” mutable tag references via resolved ID.
- **Risks:**
  - Resolution has subtle behavior when multiple images share digest (explicit IDs, multi-arch pulls).
  - `resolveImage` mutates `s.id` during lookup; callers relying on immutability need clones (as done in `ResolveReference`).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/storage/storage_src.go`
- **Purpose:** Main `ImageSource` implementation for reading images from `containers-storage`, including manifest/layer/signature export and size reporting.
- **Important symbols/config:**
  - `storageImageSource` caches manifest and tracks layer lookup state for concurrent `GetBlob`.
  - `expectedLayerDiffIDFlag` bridges TOC-identified layers to expected diffID for copy-time verification.
  - `GetBlob` exports layer diffs uncompressed through temp files (reduces lock hold time), or returns big-data blobs by digest key.
  - `LayerInfosForCopy` reconstructs copy-facing blob infos from physical layer chain + manifest semantics, inserts empty-layer gzip blob, strips chunked-compression annotations.
  - `GetSignaturesWithFormat` decodes concatenated signature data using stored lengths.
  - `getSize` sums big-data sizes + signature sizes + uncompressed layer sizes (with documented inaccuracy for some additional-layer-store cases).
- **Dependencies:** Storage layer/image APIs, manifest parsing, TOC annotations map, tempdir/ioutils wrappers.
- **Integration role:** Read-side counterpart to `storage_dest`; serves copy/export paths with normalized uncompressed layer streams.
- **Risks:**
  - Size reporting may be incomplete when `UncompressedSize` is unavailable.
  - TOC-layer retrieval depends on persisted `expected-layer-diffid` flag integrity.
  - Temp-file lifecycle differs across OS unlink semantics; correctness depends on wrapper close behavior.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/storage/storage_transport.go`
- **Purpose:** Transport registration and parsing/validation of `containers-storage:` references, including optional store spec (`[driver@graphroot+runroot:opts]`).
- **Important symbols/config:**
  - Global `Transport` (`StoreTransport`) and `init()` registration with `transports.Register`.
  - `ParseReference` parses optional store spec, opens/chooses `storage.Store`, then parses name/digest/ID forms.
  - `ParseStoreReference` disambiguates digest vs image ID, supports truncated IDs if resolvable locally.
  - `GetStore` lazily initializes default store with configured UID/GID maps.
  - `ValidatePolicyConfigurationScope` validates policy scope grammar and absolute path constraints.
- **Dependencies:** `go.podman.io/storage` store creation/lookup, docker reference parser, digest parser.
- **Integration role:** Entry point binding textual transport references to concrete `storageReference` + store context.
- **Risks:**
  - Truncated-ID heuristics can surprise callers if short names overlap ID prefixes.
  - Deprecated `GetImage/GetStoreImage` intentionally retain legacy semantics that may ignore embedded IDs; newer flows should use `ResolveReference`.


