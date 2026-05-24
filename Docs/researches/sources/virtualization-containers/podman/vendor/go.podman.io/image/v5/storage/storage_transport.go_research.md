# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/storage/storage_transport.go

Source group: `group-035730-85a81f4470ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/storage/storage_dest.go`

- **Purpose**
  - Implements `types.ImageDestination` for `containers-storage`: receives blobs/manifests/signatures, stages layer data, resolves/reuses layers, and commits a final storage image record.
  - Handles both ordinary full-layer writes and partial zstd:chunked pulls (`PutBlobPartial`).

- **Important symbols / configuration**
  - `storageImageDestination`: core destination state (temp dir, manifest/config/signatures, layer mapping, concurrency state).
  - `storageImageDestinationLockProtected`: mutable concurrent state guarded by `s.lock` (`blobDiffIDs`, `filenames`, `indexToDiffID`, `indexToTOCDigest`, `diffOutputs`, etc.).
  - `queueOrCommit` + `commitLayer`: ordered layer commit pipeline with single-worker behavior despite concurrent `PutBlob` calls.
  - `trustedLayerIdentityDataLocked`: central consistency logic for picking layer identity (DiffID vs TOC) safely.
  - `computeID`: image ID strategy; extends traditional ID when any layer was TOC-identified to avoid ambiguous identity reuse.
  - `PutBlobWithOptions` / `putBlobToPendingFile`: writes incoming blob to temp file, computes digest+DiffID, records cache pairs.
  - `PutBlobPartial`: chunked partial pull path with TOC/DiffID ambiguity controls and fallback signaling.
  - `CommitWithOptions`: validates manifest digest expectations, commits all layers, persists big data/metadata/signatures, creates or reuses image record.

- **Dependencies**
  - `go.podman.io/storage` (layer/image CRUD, staged layer APIs, additional layers, big data).
  - `chunked`, `toc`, `archive` (partial pulls, TOC extraction, decompression/diff handling).
  - c/image internal `private`, `manifest`, `signature`, blob cache interfaces.
  - `go-digest`, OCI image-spec types.

- **Integration role**
  - Write-side counterpart to `storage_src.go`; materializes incoming image streams into c/storage layer chains + image metadata.
  - Works with `storage_image.go` key helpers (`manifestBigDataKey`, `signatureBigDataKey`, metadata struct).
  - Works with `storage_reference.go` resolution semantics via `imageRef`.

- **Risks**
  - Concurrency complexity: lock-protected maps plus unlocked commit path require invariant discipline.
  - Security/consistency edge cases around TOC-vs-diff “two views” ambiguity; code has explicit guardrails but behavior is subtle.
  - Several long TODOs note non-cancellable I/O paths (`io.Copy`, diff extraction).
  - Duplicate image ID handling updates existing big data and may overwrite prior signature blobs (not merged).

- **Study notes**
  - Read in order: `PutBlobWithOptions` → `queueOrCommit` → `commitLayer` → `createNewLayer` → `CommitWithOptions`.
  - Pay special attention to comments around `blobDiffIDs` trust model and TOC identity decisions.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/storage/storage_image.go`

- **Purpose**
  - Shared helpers/types for storage image metadata and image construction with known size.

- **Important symbols / configuration**
  - `manifestBigDataKey(digest)`: names manifest blobs in image bigdata using digest-specific key.
  - `signatureBigDataKey(digest)`: per-manifest-instance signature key naming.
  - `storageImageMetadata`: JSON metadata (`SignatureSizes`, `SignaturesSizes`) persisted in `storage.Image.Metadata`.
  - `newImage`: builds source (`newImageSource`), converts to `types.ImageCloser`, computes and stores size.
  - `storageImageCloser.Size()`: returns precomputed image size.

- **Dependencies**
  - `go.podman.io/storage` constants and image store APIs.
  - c/image `internal/image`, `types`, `go-digest`.

- **Integration role**
  - Glue layer used by both source and destination paths:
    - destination writes metadata + bigdata keys
    - source reads metadata + manifests/signatures using same key conventions.

- **Risks**
  - Key-format correctness is critical for compatibility and avoiding key collisions.
  - `newImage` error chain depends on both source creation and size computation behavior.

- **Study notes**
  - Treat this as the schema contract file for manifest/signature keying and metadata format.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/storage/storage_reference.go`

- **Purpose**
  - Defines `storageReference` identity model (name and/or ID bound to a concrete store) and resolves references to actual stored images.

- **Important symbols / configuration**
  - `storageReference{transport, named, id}` with constructor `newReference` validation.
  - `resolveImage`: multi-step resolution:
    - direct named lookup
    - digest-based lookup + repo match
    - multi-arch disambiguation via `multiArchImageMatchesSystemContext`.
  - Policy scope/namespace generators:
    - `PolicyConfigurationIdentity`
    - `PolicyConfigurationNamespaces`.
  - `ResolveReference(ref)`: returns pinned reference (with resolved ID) + image object.

- **Dependencies**
  - c/image `reference`, `manifest`, `transports`, `types`.
  - `go.podman.io/storage` image APIs.
  - `go-digest`, `logrus`.

- **Integration role**
  - Canonical resolver used by source/destination creation and delete flows.
  - Bridges user-facing references to stable image identity in local storage.

- **Risks**
  - Name+digest+ID combinations are subtle; incorrect assumptions can target wrong image.
  - Multi-arch digest references can map to different per-platform instances; logic depends on stored manifest list data.

- **Study notes**
  - Compare `resolveImage` behavior with deprecated transport `GetImage` semantics in `storage_transport.go`; new code should prefer `ResolveReference`.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/storage/storage_src.go`

- **Purpose**
  - Implements `types.ImageSource` for `containers-storage`: serves manifests, blobs/layers, signatures, and layer info for copy/export.

- **Important symbols / configuration**
  - `storageImageSource`: holds resolved `storage.Image`, cached manifest, parsed metadata, and synchronized blob-read state.
  - `getBlobMutexProtected.digestToLayerID`: maps returned digest to specific layer ID (important for TOC-identified layers).
  - `GetBlob`: resolves digest to layer or bigdata; exports layer as uncompressed stream via temp file indirection.
  - `LayerInfosForCopy`: reconstructs copy layer infos from physical layer chain + manifest semantics; handles empty layers.
  - `buildLayerInfosForCopy`: aligns manifest logical layers with physical layers and strips compression-related TOC annotations.
  - `GetSignaturesWithFormat`: reconstructs signature slices using stored size metadata and bigdata blob.
  - `expectedLayerDiffIDFlag`: untrusted diffID marker used when layer identity came from TOC path.

- **Dependencies**
  - `go.podman.io/storage` layer/image APIs and `Diff`.
  - c/image `manifest`, `signature`, `internal/image`.
  - `archive`, `toc`, `tmpdir`, `ioutils`, `go-digest`.

- **Integration role**
  - Read-side counterpart to `storage_dest.go`; consumes bigdata/metadata conventions written during commit.
  - Supplies normalized uncompressed layer streams to higher-level copy logic.

- **Risks**
  - Digest trust boundary: TOC-identified layers may rely on `expected-layer-diffid` and external verification by generic code.
  - Temp-file lifecycle/caller-close assumptions (cleanup fallback paths).
  - `getSize` may be inaccurate/fragile for additional layer store cases (explicit FIXME).

- **Study notes**
  - Key path to understand export semantics: `GetManifest` → `LayerInfosForCopy` → `GetBlob`.
  - Verify how annotation stripping prevents stale compression metadata after format conversion.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/storage/storage_transport.go`

- **Purpose**
  - Registers and implements the `containers-storage` transport: parsing references, store selection, policy-scope validation, and legacy image lookup helpers.

- **Important symbols / configuration**
  - `Transport` global registration in `init()`.
  - `StoreTransport` interface: store management + parsing + legacy methods.
  - `ParseReference` / `ParseStoreReference`:
    - supports optional `[driver@graphroot+runroot:opts]` store prefix
    - supports `name[:tag][@digest][@id]` and truncated local IDs.
  - `GetStore`: lazy-initializes default store with optional UID/GID maps.
  - `ValidatePolicyConfigurationScope`: validates policy namespace format.
  - `validateImageID`: full ID validator (expects sha256-like hex via digest parse).

- **Dependencies**
  - c/image `reference`, `types`, `transports`.
  - `go.podman.io/storage` store APIs/options.
  - `idtools` for default ID mapping, `go-digest`, `logrus`.

- **Integration role**
  - Entry point that converts transport strings into `storageReference` used by source/destination/reference logic.
  - Encapsulates store binding so parsed references remain stable even if transport default store later changes.

- **Risks**
  - Ambiguity handling between digest and image ID is complex; parser mistakes would mis-resolve references.
  - Deprecated `GetImage` / `GetStoreImage` semantics can violate identity stability; code comments steer callers to `ResolveReference`.
  - Store-prefix parsing requires absolute paths; misconfiguration fails early.

- **Study notes**
  - For behavior debugging, trace: `ParseReference` → `ParseStoreReference` → `newReference` → later `resolveImage`.
  - Keep in mind truncated-ID support depends on current store contents (context-sensitive parsing).

