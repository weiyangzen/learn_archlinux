# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/digesting_reader.go

Source group: `group-037471-b356e06a084b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/blob.go`

- **Purpose**
  - Implements the core blob copy pipeline (`copyBlobFromStream`) for configs/layers: verify digest, progress accounting, decrypt/detect compression/recompress/encrypt, upload, then finalize metadata.
- **Important symbols/config**
  - `copyBlobFromStream(...)`: central stream pipeline coordinator.
  - `sourceStream{reader, info}`: mutable stream+blob metadata state passed across pipeline steps.
  - `errorAnnotationReader`: wraps read errors so `PutBlob` failures are attributed to source-read failures.
  - `updatedBlobInfoFromUpload`: normalizes uploaded blob info, intentionally clears `URLs`.
- **Dependencies**
  - Internal steps from sibling files: decryption/compression/encryption/progress reader.
  - Destination API: `dest.PutBlobWithOptions(...)`.
  - Digest validation via `digestingReader`.
- **Integration role**
  - Acts as the handoff point between layer/config acquisition (`single.go`) and destination persistence (`private.ImageDestination`).
  - Updates compression/crypto fields used later for manifest updates.
- **Risks**
  - Pipeline side effects rely on strict order; reordering can break digest checks or metadata edits.
  - `getOriginalLayerCopyWriter` branch must drain remainder to compute DiffIDs; missing drain would cause incomplete downstream state.
  - Explicit refusal of decrypt+encrypt in same copy path.
- **Study notes**
  - Track invariants near end: digest mismatch checks, `validationSucceeded`, and cache recording gate.
  - The “cannot modify manifest” guard affects whether transformation is legal.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/compression.go`

- **Purpose**
  - Encapsulates compression detection and transform decisions (preserve/compress/recompress/decompress), plus cache bookkeeping for validated digest relationships.
- **Important symbols/config**
  - `blobPipelineDetectCompressionStep`, `blobPipelineCompressionStep`.
  - `bpCompressionStepData`: carries operation semantics, uploaded algorithm/annotations, compressor names, closers.
  - `bpcOperation` enum (`bpcOpCompressUncompressed`, `bpcOpRecompressCompressed`, etc.).
  - `defaultCompressionFormat = gzip`, `compressionBufferSize = 1MiB`.
  - `expectedBaseCompressionFormats`: media type sanity map.
- **Dependencies**
  - `pkg/compression`, `chunked/toc`, `internal/blobinfocache`, manifest/media-type helpers.
- **Integration role**
  - Called from blob pipeline in `blob.go`; edits `types.BlobInfo` compression fields and records safe cache mappings used for future blob reuse/substitution.
- **Risks**
  - Several paths reset digest/size to unknown; manifest update logic must later carry correct values.
  - `uploadedAnnotations` for compressed outputs are valid only after stream consumption.
  - Cache recording intentionally avoids encrypted/decrypted paths; bypassing this could poison reuse decisions.
- **Study notes**
  - Distinguish “actual stream action” vs `uploadedOperation` (metadata intent can differ from runtime mechanics).
  - Note conservative handling of zstd:chunked TOC data.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/copy.go`

- **Purpose**
  - Entry point `Image(...)` orchestrating full copy lifecycle: source/destination setup, concurrency controls, single vs multi-image flow, commit.
- **Important symbols/config**
  - `Options`: extensive behavior contract (signing, digest preservation, manifest selection, encryption/decryption, concurrency, optimization, compression format enforcement, timestamping).
  - `ImageListSelection`/`SparseManifestListAction` enums.
  - `copier` struct: shared per-operation state including cache, signers, semaphore.
  - `shouldRequireCompressionFormatMatch`.
- **Dependencies**
  - Internal image/source/destination abstractions, signature policy, manifest parsing, semaphore, terminal detection.
- **Integration role**
  - Initializes and wires everything consumed by `single.go`/`multiple.go`, then finalizes with `CommitWithOptions`.
- **Risks**
  - Option interactions are complex (`ForceCompressionFormat` requires explicit destination compression format).
  - Concurrency behavior changes depending on source/destination thread-safety capabilities.
  - Misconfigured selection settings can fail late on list handling.
- **Study notes**
  - Read this file first for control-flow map, then dive into `single.go` and `multiple.go`.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/digesting_reader.go`

- **Purpose**
  - Streaming digest validator for blob content.
- **Important symbols/config**
  - `digestingReader` with `validationFailed` / `validationSucceeded` flags.
  - `newDigestingReader(source, expectedDigest)` validates digest spec/algorithm up front.
  - `Read`: updates hash on bytes; verifies at EOF.
- **Dependencies**
  - `opencontainers/go-digest`.
- **Integration role**
  - First safety layer in blob pipeline (`blob.go`) to verify source bytes match expected digest.
- **Risks**
  - Validation only finalizes at EOF; short-circuit reuse paths may never hit EOF, so callers must treat flags correctly (which `blob.go` does).
- **Study notes**
  - Error message wording is used for digest mismatch attribution; useful in troubleshooting copy integrity failures.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/encryption.go`

- **Purpose**
  - Implements decryption/encryption pipeline steps and resulting crypto metadata updates.
- **Important symbols/config**
  - `isOciEncrypted` (suffix `+encrypted` heuristic).
  - `blobPipelineDecryptionStep`, `blobPipelineEncryptionStep`.
  - `bpDecryptionStepData`, `bpEncryptionStepData` with update methods.
- **Dependencies**
  - `github.com/containers/ocicrypt`, OCI descriptor types.
- **Integration role**
  - Plugged into `copyBlobFromStream`; transforms stream and annotations while forcing digest/size recomputation.
- **Risks**
  - Requires manifest mutability; blocked when signatures/preserve-digest/digested-destination prohibit edits.
  - Decrypt removes `org.opencontainers.image.enc*` annotations; downstream must rely on refreshed annotations.
- **Study notes**
  - Encryption finalizer is deferred logical state: annotations only known after stream finalize (`finalizer()`).

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/manifest.go`

- **Purpose**
  - Chooses manifest/list MIME conversion strategies under destination support, forced type, compression constraints, and encryption constraints.
- **Important symbols/config**
  - `determineManifestConversion(...)` → `manifestConversionPlan`.
  - `determineListConversion(...)`.
  - `preferredManifestMIMETypes`, `allManifestMIMETypes`.
  - `orderedSet` utility for stable deduplicated preference ordering.
- **Dependencies**
  - Manifest capability checks (`MIMETypeSupportsEncryption`, compression algorithm support).
- **Integration role**
  - Feeds `single.go` and `multiple.go` with ordered fallback formats to attempt when upload/type conversion fails.
- **Risks**
  - If `cannotModifyManifestReason` is set, conversion is effectively disabled; caller must handle likely destination rejection.
  - Forced MIME type can conflict with encryption/compression requirements and hard-fail.
- **Study notes**
  - Error paths are intentionally specific; useful for mapping user-facing failure explanations.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/multiple.go`

- **Purpose**
  - Handles multi-arch manifest-list copying, selective instance operations, optional cloning for missing compression variants, and optional stripping of instances.
- **Important symbols/config**
  - `instanceOp{copy|clone|delete}` and `prepareInstanceOps`.
  - `determineSpecificImages` combines digest-based and platform-based filtering.
  - `copyMultipleImages` orchestrates per-instance copy/clone/delete, list edit application, upload fallback types, signatures.
- **Dependencies**
  - Manifest list internals, compression algorithm validation, source/destination copy via `copySingleImage`.
- **Integration role**
  - Multi-image branch called from `copy.go` when list copy is requested/supported.
- **Risks**
  - Certain combinations unsupported (e.g., `EnsureCompressionVariantsExist` with `CopySpecificImages`).
  - Manifest mutability restrictions can block delete/edit operations.
  - Delete operations must run in reverse index order (implemented) to avoid index shifts.
- **Study notes**
  - `copyLen` excludes deletes; progress reporting uses this for user-visible counts.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/progress_bars.go`

- **Purpose**
  - Progress-bar/spinner infrastructure for blob/config copy and partial fetch reporting.
- **Important symbols/config**
  - `newProgressPool`, `createProgressBar`, `mark100PercentComplete`.
  - `customPartialBlobDecorFunc` shows skipped bytes for partial pulls.
  - `blobChunkAccessorProxy` wraps chunk fetches to increment progress by requested lengths.
- **Dependencies**
  - `mpb/v8`, destination chunk APIs via `private.BlobChunkAccessor`.
- **Integration role**
  - Used by `single.go` layer/config copy paths.
- **Risks**
  - `pool.Wait()` hangs unless every bar is completed or aborted; comments emphasize defer discipline.
  - Unknown-size behavior differs in `mpb`, requiring explicit completion logic.
- **Study notes**
  - Distinguish TTY vs non-TTY behavior (`printCopyInfo` fallback in `copy.go`).

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/progress_channel.go`

- **Purpose**
  - Channel-based progress reporter independent of terminal bars.
- **Important symbols/config**
  - `progressReader` emits `ProgressEventNewArtifact`, periodic `ProgressEventRead`, and `ProgressEventDone`.
  - Tracks cumulative and interval delta offsets.
- **Dependencies**
  - `types.ProgressProperties`.
- **Integration role**
  - Optional wrapper inserted in `blob.go` before upload when `Options.Progress` is configured.
- **Risks**
  - Sends on channel synchronously; a blocked receiver can stall copy.
  - Interval-based reporting is wall-clock driven (`time.Since`), not byte-threshold driven.
- **Study notes**
  - `reportDone()` is critical for consumers expecting lifecycle completion events.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/sign.go`

- **Purpose**
  - Signer setup, signature retrieval validation, and manifest signing.
- **Important symbols/config**
  - `setupSigners`: merges supplied signers + optional simple-signing/sigstore signers.
  - `sourceSignatures`: loads/removes existing signatures and pre-checks destination signature support.
  - `createSignatures`: signs manifest with explicit or inferred destination identity.
- **Dependencies**
  - simple-signing, sigstore, internal signer helpers, destination signature support APIs.
- **Integration role**
  - Used by both single and multi-image copy flows before/after manifest writes.
- **Risks**
  - Identity must be fully specified; name-only refs rejected.
  - Signature presence constrains manifest mutability elsewhere.
- **Study notes**
  - `signersToClose` tracks only internally created signers; caller-owned signers remain caller responsibility.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/copy/single.go`

- **Purpose**
  - Core single-image copy engine: policy check, layer/config transfer, optional transform/encrypt/decrypt, manifest update/conversion fallback, signature storage.
- **Important symbols/config**
  - `imageCopier` state: manifest updates, conversion plan, diffID needs, mutability constraints, substitution policy, compression settings.
  - `copySingleImage`, `copyLayers`, `copyLayer`, `copyLayerFromStream`, `copyUpdatedConfigAndManifest`, `copyConfig`.
  - Optimization path: `compareImageDestinationManifestEqual`.
  - Helpers: `compressionEditsFromBlobInfo`, `updatedBlobInfoFromReuse`, `computeDiffID`.
- **Dependencies**
  - Nearly all sibling modules: blob/compression/encryption/progress/manifest/sign plus cache and source/destination APIs.
- **Integration role**
  - Called from `copy.go` for plain images and from `multiple.go` per instance/clone.
- **Risks**
  - Many feature interaction guards: signatures, preserve-digest, digested destination, encryption+zstd:chunked fallback.
  - Concurrency with semaphore + progress pool requires strict cleanup ordering (`WaitGroup` before `pool.Wait`).
  - DiffID computation goroutine/pipe lifecycle is subtle; close/error ordering matters.
- **Study notes**
  - This is the highest-complexity file; read in phases:
    1. setup/constraints (`copySingleImage` pre-layer phase),
    2. blob reuse vs partial vs full copy (`copyLayer`),
    3. manifest write fallback and signing.


