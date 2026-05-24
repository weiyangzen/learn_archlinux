# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/progress_channel.go

Source group: `group-035661-54f75a011faf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/blob.go`
- **Purpose:** Builds and executes the per-blob streaming pipeline (verify digest, progress wrapping, decrypt/detect compression/(re)compress/encrypt, upload), then returns finalized `types.BlobInfo`.
- **Important symbols/config:** `copyBlobFromStream`, `sourceStream`, `errorAnnotationReader`, `updatedBlobInfoFromUpload`; `canModifyBlob` is gated by `!isConfig` and `cannotModifyManifestReason == ""`.
- **Dependencies:** `private.ImageDestination.PutBlobWithOptions`, compression/decryption/encryption pipeline helpers, `digestingReader`, progress channel/bar plumbing, `logrus`.
- **Integration role:** Central handoff between layer/config readers (`single.go`) and destination blob writes; also updates upload metadata + validated cache recording hooks.
- **Risks:** Dual decrypt+encrypt explicitly rejected; digest validation may not complete if destination short-circuits reuse; “drain original stream” path is subtle and required for DiffID writer correctness.
- **Study notes:** The ordering of pipeline steps is intentional; comments warn that adding blob mutation reasons must also update optimize-short-circuit conditions elsewhere.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/compression.go`
- **Purpose:** Detects input compression and decides/executes preserve/compress/recompress/decompress behavior for layer streams.
- **Important symbols/config:** `defaultCompressionFormat`, `expectedBaseCompressionFormats`, `bpDetectCompressionStepData`, `bpCompressionStepData`, `bpc*` decision functions, `recordValidatedDigestData`.
- **Dependencies:** `pkg/compression`, `types.ImageDestination.DesiredLayerCompression`, `internal/blobinfocache`, `chunked/toc`, OCI/media-type constants.
- **Integration role:** Mutates `sourceStream` and upload metadata consumed by `copyBlobFromStream`; records digest↔uncompressed/compressor relations after validated reads.
- **Risks:** Metadata annotations for chunked formats are only trustworthy in specific paths; recompress/decompress resets digest/size and relies on downstream recomputation; encrypted data intentionally excluded from cache associations.
- **Study notes:** Decision tree runs ordered checks (`preserve encrypted` before conversion ops). `uploadedOperation` may differ from physical transformation intent (manifest semantics vs runtime step).

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/copy.go`
- **Purpose:** Top-level `Image()` orchestration for source→destination copy, including setup/validation, concurrency limits, single vs multi-image flow, and final commit.
- **Important symbols/config:** `Options` (large behavior surface), `ImageListSelection`, `SparseManifestListAction`, `OptionCompressionVariant`, `shouldRequireCompressionFormatMatch`, `supportsMultipleImages`.
- **Dependencies:** policy/signature/image source-destination abstractions, blob info cache, semaphore, terminal detection.
- **Integration role:** Entry point creating `copier` shared state and dispatching to `copySingleImage`/`copyMultipleImages`; controls global options that shape all lower-layer behavior.
- **Risks:** Many mutually interacting options (signatures, preserve digests, force compression, list selection) can produce hard failures; semaphore behavior changes with thread-safe transport capabilities.
- **Study notes:** Progress bars are disabled for non-TTY output; `options` is defensively copied to inject canonical digest options.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/digesting_reader.go`
- **Purpose:** Streaming digest verifier that enforces expected digest by checking full-read result at EOF.
- **Important symbols/config:** `digestingReader`, `newDigestingReader`, `validationSucceeded`, `validationFailed`.
- **Dependencies:** `opencontainers/go-digest`, `hash.Hash`, `io.Reader`.
- **Integration role:** Inserted early in blob pipeline (`blob.go`) so later cache associations and safety checks can trust validated input.
- **Risks:** Validation only occurs on full EOF; partial consumption can skip success/failure flags (caller handles this nuance).
- **Study notes:** Constructor validates digest format and algorithm availability before wrapping stream.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/encryption.go`
- **Purpose:** Handles optional per-layer decrypt/encrypt pipeline steps and crypto metadata updates.
- **Important symbols/config:** `isOciEncrypted`, `isEncrypted`, `bpDecryptionStepData`, `bpEncryptionStepData`, `blobPipelineDecryptionStep`, `blobPipelineEncryptionStep`.
- **Dependencies:** `containers/ocicrypt`, OCI descriptor types, layer annotations, copy options (`OciEncryptConfig`, `OciDecryptConfig`).
- **Integration role:** Invoked by `copyBlobFromStream`; alters stream + clears digest/size to force recomputation; writes encryption annotations via finalizer.
- **Risks:** Requires manifest mutability; decrypt strips `org.opencontainers.image.enc*` annotations; encrypt/decrypt combination is blocked by caller.
- **Study notes:** Encryption final annotations are produced only after stream finalization (`finalizer()`), so metadata is late-bound.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/manifest.go`
- **Purpose:** Computes manifest and manifest-list conversion strategy based on source type, destination capabilities, compression/encryption constraints, and mutability constraints.
- **Important symbols/config:** `determineManifestConversion`, `manifestConversionPlan`, `determineListConversion`, `preferredManifestMIMETypes`, `allManifestMIMETypes`, `orderedSet`.
- **Dependencies:** `manifest` package capability checks, internal manifest compression compatibility helpers, set utilities.
- **Integration role:** Feeds MIME-type attempt order for single-image and multi-image writes; centralizes error messaging for unsupported combinations.
- **Risks:** Destination-declared MIME support may be optimistic; forced MIME type can conflict with encryption or restrictive compression; “cannot modify” mode may rely on best-effort original reuse.
- **Study notes:** Source MIME is normalized first; candidate ordering prefers “no conversion”, then preferred types, then destination-declared fallbacks.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/multiple.go`
- **Purpose:** Implements manifest-list copy/update logic: select instances, copy/clone/delete entries, rewrite list, upload, and sign.
- **Important symbols/config:** `instanceOp{Copy,Clone,Delete}`, `prepareInstanceOps`, `determineSpecificImages`, `copyMultipleImages`, `EnsureCompressionVariantsExist`.
- **Dependencies:** internal manifest list editing APIs, platform/compression metadata from list instances, single-image copier, signature helpers.
- **Integration role:** Multi-arch coordinator built on top of `copySingleImage`; accumulates `ListEdit` operations and materializes updated list in destination-supported MIME.
- **Risks:** Cannot modify list when signatures/digested refs/preserve-digests apply; deleting all instances is rejected; clone semantics for compression variants are constrained and partly unimplemented with `CopySpecificImages`.
- **Study notes:** Delete edits are reversed by index to avoid shifting errors; list upload tries preferred type then fallback candidates.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/progress_bars.go`
- **Purpose:** Progress UI infrastructure for blob/config/partial-blob operations via `mpb`.
- **Important symbols/config:** `newProgressPool`, `createProgressBar`, `mark100PercentComplete`, `blobChunkAccessorProxy.GetBlobAt`, `customPartialBlobDecorFunc`.
- **Dependencies:** `mpb` decorators, `private.BlobChunkAccessor`, timing math.
- **Integration role:** Used by layer/config copy paths and partial-fetch wrapper; handles both known-size bars and unknown-size spinners.
- **Risks:** Unfinished/unanorted bars can deadlock `pool.Wait()`; unknown-size behavior in `mpb` requires explicit completion handling.
- **Study notes:** Non-TTY mode suppresses bar rendering elsewhere; partial mode reports “skipped bytes” based on refill.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/progress_channel.go`
- **Purpose:** Emits machine-readable progress events (`new/read/done`) on a configured channel while reading streams.
- **Important symbols/config:** `progressReader`, `newProgressReader`, `reportDone`, interval-based `Read`.
- **Dependencies:** `types.ProgressProperties`, `time`, `io.Reader`.
- **Integration role:** Optional wrapper in `copyBlobFromStream` when `Options.Progress` and `ProgressInterval` are set.
- **Risks:** Event emission is synchronous channel send; slow/unconsumed channels can backpressure reads.
- **Study notes:** Tracks both absolute offset and per-interval delta (`OffsetUpdate`) for consumers.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/sign.go`
- **Purpose:** Signer lifecycle and signature flow management for source signature carry-over and new signature creation.
- **Important symbols/config:** `setupSigners`, `sourceSignatures`, `createSignatures`; options `Signers`, `SignBy`, `SignBySigstorePrivateKeyFile`, passphrases.
- **Dependencies:** simple-signing, sigstore signer APIs, destination signature capability checks.
- **Integration role:** Called by single/multi copy flows before and after manifest writes; contributes to “cannot modify manifest” decisions.
- **Risks:** Identity must be fully specified Docker reference; destination may reject signatures; signer cleanup is deferred to copier close.
- **Study notes:** Existing `options.Signers` are reused (not auto-closed); per-copy created signers are tracked and closed.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/copy/single.go`
- **Purpose:** Full single-image copy pipeline: policy check, manifest planning, layer/config copy, possible manifest conversion retries, signature writeback.
- **Important symbols/config:** `imageCopier`, `copySingleImage`, `copyLayers`, `copyLayer`, `copyLayerFromStream`, `copyUpdatedConfigAndManifest`, `compressionEditsFromBlobInfo`.
- **Dependencies:** manifest/image abstractions, blob cache reuse APIs, compression/encryption helpers, concurrency semaphore, progress bars, TOC digest helpers.
- **Integration role:** Core implementation used directly for single images and per-instance from multi-image flow; drives lower-level blob pipeline in `blob.go`.
- **Risks:** Many gating constraints (signatures, digested destination refs, preserve-digests, conversion incompatibilities); DiffID computation involves concurrent pipe/goroutine coordination; reuse/substitution is intentionally restricted for safety.
- **Study notes:** Optimization path (`OptimizeDestinationImageAlreadyExists`) is carefully conditioned; zstd:chunked is explicitly downgraded under encryption scenarios.

