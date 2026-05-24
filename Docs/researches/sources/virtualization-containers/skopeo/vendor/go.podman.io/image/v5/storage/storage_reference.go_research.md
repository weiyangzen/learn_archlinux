# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/storage/storage_reference.go

Source group: `group-037538-8fa8a013caa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/storage/storage_dest.go`
- **Purpose:** Implements `types.ImageDestination` for `containers-storage`, handling blob ingest, optional partial pulls, layer commit ordering, manifest/signature staging, and final image creation in local storage.
- **Important symbols/config:** `storageImageDestination`, `storageImageDestinationLockProtected`, `addedLayerInfo`, `trustedLayerIdentityData`, `PutBlobWithOptions`, `PutBlobPartial`, `TryReusingBlobWithOptions`, `queueOrCommit`, `commitLayer`, `createNewLayer`, `CommitWithOptions`; destination properties include `HasThreadSafePutBlob=true`, `DesiredLayerCompression=PreserveOriginal`, `MustMatchRuntimeOS=true`.
- **Identity/security model:** Distinguishes compressed digest vs TOC digest vs DiffID; centralizes safe layer identity derivation in `trustedLayerIdentityDataLocked`; avoids trusting unvalidated config DiffIDs for dedupe decisions; adds TOC-aware image-ID derivation when TOC-based layer identity is used.
- **Concurrency/integration role:** Supports concurrent blob upload/reuse calls with mutex-protected maps and a single-worker queue/commit design so layer commits occur in parent-first order while allowing parallel fetch/stage activity.
- **Partial pull path:** Uses `chunked.NewDiffer` + staged layers (`PrepareStagedLayer`/`ApplyStagedLayer`), bridges chunk fetch via `zstdFetcher`, and enforces fallback rules when TOC/DiffID ambiguity cannot be safely resolved.
- **Storage integration:** Persists config/manifest/signatures as image big-data entries; writes metadata JSON (`storageImageMetadata`); creates or reuses `storage.Image` by computed/intended ID; updates names and optional resolved reference.
- **Key risks:** Complex state coupling across `indexToDiffID`, `indexToTOCDigest`, `blobDiffIDs`; deferred/late DiffID availability; correctness relies on strict call order (`NoteOriginalOCIConfig` before TOC-sensitive operations, `PutManifest` before final commit), and several “internal error” branches indicate fragile invariants.
- **Study notes:** Focus on the long comments around TOC ambiguity and “view” consistency; trace lifecycle: `PutBlob*`/`TryReusingBlob*` -> `queueOrCommit`/`commitLayer` -> `CommitWithOptions`; this file is the core correctness boundary for dedupe, security, and performance.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/storage/storage_image.go`
- **Purpose:** Small helpers around storage-backed image objects and shared metadata/key utilities.
- **Important symbols/config:** `ErrNoSuchImage`, `manifestBigDataKey`, `signatureBigDataKey`, `storageImageMetadata`, `storageImageCloser`, `newImage`.
- **Integration role:** Provides key naming conventions used by both source/destination paths for manifest/signature big-data lookup and persistence; wraps `types.ImageCloser` with cached size.
- **Dependencies:** `go.podman.io/storage` for big-data prefix constants/errors; `go.podman.io/image/v5/internal/image` for source-to-image conversion.
- **Risks:** Key-generation depends on digest validation and exact naming conventions; mismatches break cross-version compatibility for manifest/signature retrieval.
- **Study notes:** Treat this as shared contract glue; `storageImageMetadata` schema stability matters because it is persisted in `storage.Image.Metadata`.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/storage/storage_reference.go`
- **Purpose:** Defines `storageReference` resolution semantics (name/tag/digest/ID) and policy identity namespace behavior for `containers-storage` references.
- **Important symbols/config:** `storageReference`, `newReference`, `resolveImage`, `multiArchImageMatchesSystemContext`, `StringWithinTransport`, `PolicyConfigurationIdentity`, `PolicyConfigurationNamespaces`, `ResolveReference`.
- **Resolution behavior:** Resolves by explicit name, then digest-scoped image set with repo matching; handles multi-arch manifest-list digest collisions by preferring system-context-matching instance.
- **Integration role:** Supplies stable resolved references (with image ID) to avoid tag drift; used by source/destination constructors and delete/new image operations.
- **Dependencies:** Docker reference parsing, manifest-list APIs, storage image/digest metadata conventions (`manifestBigDataKey`, `storage.ImageDigestBigDataKey`).
- **Risks:** Ambiguity when multiple images share digest/repo; correctness depends on big-data presence for chosen platform instance; mutable tags can still invalidate named lookups later.
- **Study notes:** Read `resolveImage` and `ResolveReference` together; they encode subtle “same logical reference, stable physical image” semantics.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/storage/storage_src.go`
- **Purpose:** Implements `types.ImageSource` for local storage, exposing manifest/layers/signatures and translating storage-layer representation into copy-friendly blob streams.
- **Important symbols/config:** `storageImageSource`, `getBlobMutexProtected`, `expectedLayerDiffIDFlag`, `GetBlob`, `GetManifest`, `LayerInfosForCopy`, `buildLayerInfosForCopy`, `GetSignaturesWithFormat`, `getSize`.
- **Blob/layer behavior:** Returns uncompressed layer diffs; writes diff stream to temp file before returning to reduce time holding storage locks; supports TOC-identified layers via `digestToLayerID` mapping plus expected DiffID flag.
- **Manifest/signature handling:** Prefers digest-specific manifest key when available, falls back to default key; reconstructs signatures from concatenated blob using persisted size metadata.
- **Integration role:** Acts as read-side counterpart to destination metadata/layout decisions, including TOC-related annotations stripping for recomposed layer infos.
- **Dependencies:** `storage.Store` APIs (`Diff`, `ImageBigData`, `Layer`), manifest parsing, archive compression constants, chunked TOC annotation map.
- **Risks:** Size accounting may be partial/inaccurate for some additional-layer-store cases; TOC paths rely on untrusted flag content and later caller-side digest verification; temporary file lifecycle is platform-sensitive.
- **Study notes:** Track the contract between `LayerInfosForCopy` and `GetBlob` for TOC-backed layers; this is where destination-side flags become source-side lookup behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/storage/storage_transport.go`
- **Purpose:** Registers and implements `containers-storage` transport parsing, store selection, policy-scope validation, and legacy image lookup helpers.
- **Important symbols/config:** `StoreTransport` interface, `storageTransport`, `Transport` singleton, `ParseReference`, `ParseStoreReference`, `GetStore`, `ValidatePolicyConfigurationScope`, `validateImageID`, `minimumTruncatedIDLength=3`.
- **Reference grammar/integration:** Supports optional store prefix (`[driver@graphroot+runroot:opts]`) plus name/tag/digest and optional image ID suffix; expands truncated IDs when resolvable in store.
- **Store behavior:** Uses explicit per-reference store when encoded; otherwise lazy-initializes default store via `storage.DefaultStoreOptions` with configurable UID/GID maps.
- **Policy role:** Produces/validates policy scopes tied to storage location + repository hierarchy, enabling trust policy matching at varying granularity.
- **Dependencies:** `go.podman.io/storage` store APIs/options, Docker reference parsing, digest parsing, transports registry.
- **Risks:** Ambiguity between digest and ID forms around `@`; truncated ID acceptance can surprise users if short-but-valid prefixes collide; strict absolute-path checks can reject malformed policy/store specs.
- **Study notes:** `ParseReference` and `ValidatePolicyConfigurationScope` define external contract surface; changes here impact CLI/API compatibility and policy resolution semantics.

