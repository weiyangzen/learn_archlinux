# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/progress_channel.go

Source group: `group-027940-67eb0834a9c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/blob.go`

- **Purpose**: Builds and executes the core blob-copy pipeline for one stream (`copyBlobFromStream`): verify digest, progress wrapping, optional decrypt/detect-compress/compress/encrypt, upload, then normalize returned `BlobInfo`.
- **Important symbols/config**
  - `copyBlobFromStream(...)`: central pipeline orchestrator for layer/config payloads.
  - `sourceStream`: mutable `(reader, info)` state passed across pipeline steps.
  - `errorAnnotationReader`: rewrites read errors so `PutBlob` failures are correctly attributed to source-read path.
  - `updatedBlobInfoFromUpload`: resets URLs and preserves metadata ownership expectations.
- **Dependencies**: `private.PutBlobWithOptions`, `types.BlobInfo`, compression/encryption step helpers, `digestingReader`, progress channel/bar plumbing.
- **Integration role**: Called by config/layer copy paths in `single.go`; acts as shared data plane for both copied configs and layers.
- **Risks**
  - Digest validation only guaranteed if stream is fully consumed; partial-consumption path relies on later invariants.
  - Explicitly rejects decrypt+encrypt in same pass.
  - `getOriginalLayerCopyWriter` forces draining full input after upload; easy to regress if pipeline consumers change.
- **Study notes**: The `canModifyBlob` gate and warning comments are tightly coupled with “already exists” optimization checks elsewhere.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/compression.go`

- **Purpose**: Compression detection, transformation decisions, execution, and cache metadata recording.
- **Important symbols/config**
  - `defaultCompressionFormat = gzip`, `compressionBufferSize = 1MiB`.
  - `blobPipelineDetectCompressionStep`: peeks stream format, handles zstd:chunked TOC annotation reinterpretation.
  - `blobPipelineCompressionStep`: dispatches operation (`preserve/compress/recompress/decompress`).
  - `bpCompressionStepData.recordValidatedDigestData`: records digest/compressor relations into blob cache, with encryption-aware safety limits.
  - `compressedStream` + `compressGoroutine`: async pipe-based compression.
- **Dependencies**: `pkg/compression`, `internal/blobinfocache`, `chunked/toc`, manifest mediatype constants.
- **Integration role**: Mid-pipeline transformation stage used by `blob.go`; also supplies metadata edits for manifest updates/reuse heuristics.
- **Risks**
  - Several code paths clear digest/size (`Digest:"", Size:-1`) and rely on recomputation correctness.
  - Conservative cache policy for compressed variants means missed reuse opportunities.
  - Annotation correctness (especially TOC-related) depends on full stream consumption timing.
- **Study notes**: `bpcOperation` is key for understanding what cache facts are safe to persist.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/copy.go`

- **Purpose**: Top-level entrypoint (`Image`) orchestrating source/destination setup, policy checks, concurrency controls, signer setup, and single vs multi-image flow.
- **Important symbols/config**
  - `Options`: full external behavior surface (signing, digest preservation, list selection, encryption, compression forcing, parallelism, optimization flags).
  - `maxParallelDownloads` default (6) unless overridden.
  - `shouldRequireCompressionFormatMatch`: validates `ForceCompressionFormat` invariants.
  - `supportsMultipleImages`, `validateImageListSelection`, `isTTY`.
- **Dependencies**: image source/destination abstractions, policy/signature packages, blob cache, semaphore.
- **Integration role**: Root coordinator; creates shared `copier` state consumed by `single.go` and `multiple.go`.
- **Risks**
  - Many option combinations; invalid mixes are guarded but still complex.
  - Thread-safety capability detection alters concurrency model materially.
  - `digestOptions` currently internal/placeholder; future behavior changes likely.
- **Study notes**: Read this first to map lifecycle (`NewImageSource/Destination` → copy path → `CommitWithOptions`).

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/digesting_reader.go`

- **Purpose**: Streaming digest verifier wrapping a reader with end-of-stream validation.
- **Important symbols/config**
  - `newDigestingReader`: validates expected digest format + algorithm availability.
  - `Read`: updates hash incrementally; on EOF compares actual vs expected and marks success/failure flags.
- **Dependencies**: `opencontainers/go-digest`.
- **Integration role**: First integrity gate in `copyBlobFromStream`.
- **Risks**
  - Validation state only finalizes at EOF.
  - Internal comments assume `hash.Write` contract; defensive error path is “should never happen.”
- **Study notes**: Flags (`validationSucceeded/Failed`) are used by caller for post-upload sanity/caching decisions.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/encryption.go`

- **Purpose**: Handles optional OCI layer decryption/encryption pipeline stages and metadata updates.
- **Important symbols/config**
  - `isOciEncrypted` via `+encrypted` media-type suffix.
  - `blobPipelineDecryptionStep`: decrypts when media type encrypted + decrypt config available; strips encryption annotations.
  - `blobPipelineEncryptionStep`: encrypts when requested and allowed; captures `finalizer` for late annotations.
  - `updateCryptoOperation*` methods mutate output `BlobInfo` crypto state.
- **Dependencies**: `containers/ocicrypt`, OCI descriptor types.
- **Integration role**: Crypto stages are inserted in `blob.go` before/after compression.
- **Risks**
  - Manifest mutability required; fails if signatures/digest-preserve constraints prevent edits.
  - Encryption annotation finalization deferred; errors surface late.
  - Explicitly no combined decrypt+encrypt in a single copy.
- **Study notes**: Decryption clears digest/size, forcing downstream recomputation and disabling some reuse/caching assumptions.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/manifest.go`

- **Purpose**: Manifest/list MIME-type selection and conversion planning under destination support and feature constraints.
- **Important symbols/config**
  - `preferredManifestMIMETypes` prioritizes Docker v2s2 then signed v2s1.
  - `determineManifestConversion(...)`: computes preferred + fallback MIME candidates with encryption/compression compatibility filtering.
  - `determineListConversion(...)`: analogous logic for manifest lists.
  - `orderedSet`: ordered dedup helper.
- **Dependencies**: `manifest` and `internal/manifest` capability helpers; compression algorithm metadata.
- **Integration role**: Used by `single.go` and `multiple.go` to decide upload format attempts.
- **Risks**
  - “Cannot modify manifest” path may still attempt best-effort original type and defer failure to upload time.
  - Destination advertised support can be broader than actual backend acceptance; retry loop needed.
- **Study notes**: Error messages encode nuanced incompatibility causes (forced type vs encryption vs restrictive compression).

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/multiple.go`

- **Purpose**: Implements multi-architecture/list copy workflow, including selective instance copy, cloning compression variants, and sparse list edits.
- **Important symbols/config**
  - `instanceOp` (`copy/clone/delete`) + `prepareInstanceOps`.
  - `determineSpecificImages`: resolves digest + platform filters.
  - `platformCompressionMap`: tracks existing compression variants per platform.
  - `copyMultipleImages`: drives per-instance copy/replication, list edits, list type conversion attempts, signatures.
- **Dependencies**: internal list editing APIs, compression validation, reference digest handling.
- **Integration role**: Multi-image branch from `copy.go`; delegates per-instance operations to `copySingleImage`.
- **Risks**
  - Some feature combos intentionally unsupported (`EnsureCompressionVariantsExist` + `CopySpecificImages`).
  - Delete ops reverse ordering is index-sensitive; fragile if list-edit semantics change.
  - Cannot-modify constraints can block required list transformations/stripping.
- **Study notes**: Copy count excludes delete ops; progress messages reflect “generated from N images” semantics.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/progress_bars.go`

- **Purpose**: Terminal progress UI support for blob/config copies and partial-fetch display.
- **Important symbols/config**
  - `newProgressPool`, `createProgressBar`, `mark100PercentComplete`.
  - `customPartialBlobDecorFunc`: shows skipped bytes/percent for partial fetches.
  - `blobChunkAccessorProxy.GetBlobAt`: wraps chunk accessor and advances EWMA with fetched chunk sizes.
- **Dependencies**: `mpb` progress library, private chunk accessor interfaces.
- **Integration role**: Used in layer/config copy operations (`single.go`).
- **Risks**
  - `pool.Wait()` hangs if bars are not completed/aborted (explicitly documented).
  - Unknown-length chunks (`math.MaxUint64`) disable precise progress increments.
- **Study notes**: When output isn’t TTY, progress bars are discarded and caller should emit line-based copy info.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/progress_channel.go`

- **Purpose**: Emits machine-consumable progress events over `types.ProgressProperties` channel at interval.
- **Important symbols/config**
  - `newProgressReader`: emits `NewArtifact` immediately.
  - `Read`: accumulates offsets and emits periodic `Read` events.
  - `reportDone`: emits final `Done` event with totals.
- **Dependencies**: `types.ProgressProperties` event enums/fields.
- **Integration role**: Optional wrapper in `blob.go` when `Options.Progress` and interval are set.
- **Risks**
  - Channel writes are synchronous; slow/unread consumers can backpressure copy throughput.
  - Timer logic is read-driven; no events if no reads occur.
- **Study notes**: `OffsetUpdate` is delta since last emitted event, separate from absolute `Offset`.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/sign.go`

- **Purpose**: Signer lifecycle setup, source signature retrieval/validation, and new signature creation.
- **Important symbols/config**
  - `setupSigners`: merges caller-provided signers plus optional simple-signing/sigstore-created signers.
  - `sourceSignatures`: handles remove-signature options and destination signature capability check.
  - `createSignatures`: enforces fully-qualified identity and signs manifest with all signers.
- **Dependencies**: internal signer/signature packages, simple-signing, sigstore.
- **Integration role**: Called from single/multi copy flows before/after manifest writes.
- **Risks**
  - Identity requirements can fail late if destination has no canonical Docker reference.
  - Multiple signers produce indexed error/reporting paths; partial success is not retained.
- **Study notes**: Only internally created signers are closed by `copier.close`; externally supplied signers remain caller-managed.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/copy/single.go`

- **Purpose**: Full single-image copy engine: policy gate, manifest planning, layer/config transfer, optional encryption/compression transforms, manifest update/write, signatures.
- **Important symbols/config**
  - `imageCopier` state (`manifestUpdates`, `cannotModifyManifestReason`, compression requirements, substitution policy).
  - `copySingleImage`: main flow with optimization skip path (`OptimizeDestinationImageAlreadyExists`).
  - `copyLayers` / `copyLayer`: concurrent layer pipeline, reuse/partial-pull/full-copy fallback.
  - `copyLayerFromStream`, `diffIDComputationGoroutine`, `computeDiffID`: diffID side-channel computation.
  - `updatedBlobInfoFromReuse`, `compressionEditsFromBlobInfo`, `copyUpdatedConfigAndManifest`.
- **Dependencies**: almost all other files in this package (blob/compression/encryption/progress/manifest/sign) plus source/destination private APIs.
- **Integration role**: Core implementation used directly by `copy.go` and indirectly by `multiple.go`.
- **Risks**
  - High branch complexity from interactions among signatures, digest preservation, encryption, compression, reuse, and manifest conversion.
  - Explicit zstd:chunked + encryption workaround may surprise callers expecting forced format.
  - Concurrent layer copies rely on semaphore + progress pool + wait-group ordering; misuse can deadlock/hang.
  - DiffID requirements for some conversion fallback paths are intentionally unsupported.
- **Study notes**: The optimization “skip if destination manifest equal” is guarded by strict no-pending-update conditions; warning comments mark fields coupled to that predicate.

