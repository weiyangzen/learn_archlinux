# Research: sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/testutil.go

Source group: `group-035140-ab500f7db379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/LICENSE`

- **Purpose**: Declares Apache License 2.0 terms for this vendored `estargz` package, including use, redistribution, contribution, patent grant, and liability disclaimers.
- **Important legal points**:
  - Redistribution must include license text and preserve notices.
  - Modified files must be marked as changed.
  - Includes patent grant with termination on patent litigation.
  - Warranty/liability is explicitly disclaimed.
- **Dependencies/Integration role**: Not code-level, but governs compliance for any redistribution of this vendored source inside Podman/container tooling distributions.
- **Risks**:
  - Compliance risk if NOTICE/license propagation requirements are missed in downstream packaging.
  - Patent-termination clause can matter for corporate legal review.
- **Study notes**:
  - Treat this file as part of third-party attribution inventory.
  - Cross-check whether companion `NOTICE` obligations apply in this vendored subtree.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/build.go`

- **Purpose**: Implements high-level eStargz build pipeline from input tar blob (plain/gzip/zstd), including prioritization, chunk partitioning, parallel sub-build, TOC merge, and blob metadata (`DiffID`, TOC digest, uncompressed size).
- **Important symbols/config**:
  - `Build(*io.SectionReader, ...Option)`: main constructor.
  - Options: `WithChunkSize`, `WithCompressionLevel`, `WithCompression`, `WithPrioritizedFiles`, `WithAllowPrioritizeNotFound`, `WithContext`, `WithMinChunkSize`, `WithGzipHelperFunc`.
  - `Blob` exposes `DiffID()`, `TOCDigest()`, `UncompressedSize()`.
  - `sortEntries`, `moveRec`, `divideEntries`, `closeWithCombine`, `decompressBlob`.
  - Landmarks: `PrefetchLandmark` / `NoPrefetchLandmark`.
- **Dependencies**:
  - Standard libs: `archive/tar`, `compress/gzip`, `context`, `sync`, `sync/atomic`, file I/O.
  - External: `klauspost/compress/zstd`, `opencontainers/go-digest`, `golang.org/x/sync/errgroup`, local `errorutil`.
  - Uses `Writer`/TOC types from sibling estargz files.
- **Integration role**:
  - Core conversion path used by higher layers to produce lazy-pull-friendly eStargz.
  - Handles compatibility between source layer formats and chosen output compressor.
- **Risks**:
  - `DiffID`/`UncompressedSize` are only valid after full read/close; misuse can produce incorrect lifecycle assumptions.
  - `minChunkSize > 0` disables parallel part processing and changes TOC semantics (compatibility note for older readers).
  - Temp-file cleanup depends on goroutine/context/callback correctness; leaks possible if consumers misuse returned reader lifecycle.
  - Prioritized path handling is normalized; caller mistakes in path expectations can silently alter prefetch ordering.
- **Study notes**:
  - Read `Build` together with `Writer.appendTar` to understand chunk boundary behavior.
  - Track `offset` and `InnerOffset` propagation through `closeWithCombine` for multi-part merge correctness.
  - `WithGzipHelperFunc` is an extension point for faster gzip decode in constrained runtimes.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/estargz.go`

- **Purpose**: Defines runtime Reader/Writer behavior for eStargz: open/parse TOC, random-access reads, chunk lookup, verification helpers, and tar-to-eStargz writing.
- **Important symbols/config**:
  - Reader-side: `Open`, `OpenFooter`, `Lookup`, `OpenFile`, `ChunkEntryForOffset`, `VerifyTOC`, `Verifiers`.
  - Writer-side: `NewWriter*`, `AppendTar`, `AppendTarLossLess`, `Close`, `DiffID`.
  - Telemetry hooks: `Telemetry` with footer/TOC/deserialize latency callbacks.
  - Internal hot paths: `initFields`, `fileReader.ReadAt`, `parseTOC`, `isGzip`.
- **Dependencies**:
  - Standard libs for gzip, hashing, buffering, tar parsing.
  - External tar parser: `github.com/vbatts/tar-split/archive/tar` for raw accounting/lossless mode.
  - External digest + local `errorutil`; compressor/decompressor interfaces from `types.go`.
- **Integration role**:
  - Reader API underpins lazy file fetch and verification logic in snapshotter/runtime consumers.
  - Writer API underpins layer creation/repacking workflows.
  - Telemetry hooks provide observability integration points without hard-coding metrics backend.
- **Risks**:
  - `AppendTarLossLess` intentionally fails if source already contains TOC JSON; pipeline must sanitize stargz inputs first.
  - Chunk-offset math in `ReadAt` is subtle; wrong TOC or malformed chunks can cause read failures or integrity errors.
  - Hardlink resolution (`getSource`) can fail on inconsistent TOC graphs.
  - `WithTOCOffset` misuse can create invalid read ranges; guarded but still caller-sensitive.
- **Study notes**:
  - `initFields` is central for deriving runtime-only fields (`children`, `NumLink`, `nextOffset`, user/group propagation).
  - Understand difference between `Digest` (whole file payload digest) and `ChunkDigest` (per-chunk verifier source).
  - `AppendTar` may reserialize headers (non-lossless); use lossless mode when byte-preservation is required.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/gzip.go`

- **Purpose**: Provides gzip-specific implementations of `Compressor`/`Decompressor`, including TOC+footer encoding/decoding and legacy footer compatibility.
- **Important symbols/config**:
  - `GzipCompressor`, `GzipDecompressor`, `LegacyGzipDecompressor`.
  - `newGzipCompressionWithLevel`, `NewGzipCompressorWithLevel`.
  - `WriteTOCAndFooter`, `gzipFooterBytes`, `ParseFooter`, `parseTOCEStargz`.
  - Footer constants expected from `types.go` (`FooterSize`, `legacyFooterSize`).
- **Dependencies**:
  - Standard gzip/tar/json/binary libs.
  - External `opencontainers/go-digest`.
- **Integration role**:
  - Default codec path used by `Build`, `Open`, and `Writer`.
  - Legacy decompressor allows reading older stargz footer format.
- **Risks**:
  - Footer format is strict; bad extra-field parsing breaks TOC discovery.
  - `gzipFooterBytes` depends on `gzip.NoCompression` to keep exact byte size; behavior drift would be critical.
  - Error text includes a likely typo (“want E, S” while code checks `S`,`G`), which can confuse debugging.
- **Study notes**:
  - TOC digest is computed over raw TOC JSON payload, not compressed bytes.
  - Multistream is disabled when decoding TOC gzip stream to isolate first stream semantics.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/testutil.go`

- **Purpose**: Large test harness for validating estargz build/open/verify behavior across compressors, tar formats, path prefixes, chunking modes, and failure scenarios.
- **Important symbols/config**:
  - Entry test suites: `CompressionTestSuite`, `testBuild`, `testDigestAndVerify`, `testWriteAndOpen`.
  - Test abstraction interfaces: `TestingController`, `TestingT`, `Runner`.
  - Key helpers: `buildTar`, `compressBlob`, `rewriteTOCJSON`, `parseStargz`, `CheckGzipHasStreams`, many `stargzCheck` assertions.
  - Coverage includes xattrs, ownership, symlink/hardlink/device/fifo, lossless mode, telemetry callback invocation.
- **Dependencies**:
  - Standard testing-adjacent utilities, crypto hash/rand.
  - External zstd/digest and local estargz APIs.
- **Integration role**:
  - Acts as behavioral spec for correctness and compatibility expectations.
  - Validates invariants relied on by runtime consumers (chunk verifiability, deterministic metadata handling).
- **Risks**:
  - Broad matrix tests can be expensive; brittle assumptions (e.g., compression size comments) may vary by environment/library version.
  - Some TODO-marked gaps (e.g., certain invalid TOC checks) indicate incomplete negative coverage.
  - Random content generation can make reproducing failures harder without seed capture.
- **Study notes**:
  - Use this file to infer intended semantics where production code is non-obvious.
  - `stargzCheck` helpers are a practical map of expected Reader/Writer observable behavior.
  - Lossless tests are especially important for downstream pipelines that need tar-byte preservation.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containerd/stargz-snapshotter/estargz/types.go`

- **Purpose**: Defines core protocol/types/constants/interfaces for eStargz TOC model and pluggable compression/decompression.
- **Important symbols/config**:
  - Constants: `TOCTarName`, `FooterSize`, `legacyFooterSize`, annotation keys, landmark filenames.
  - Data types: `JTOC`, `TOCEntry`, `TOCEntryVerifier`.
  - Interfaces: `Compression`, `Compressor`, `Decompressor`, `WriteFlushCloser`.
  - `TOCEntry` methods: `Stat`, `ForeachChild`, `LookupChild`, `NextOffset`, `ModTime`.
- **Dependencies**:
  - Standard tar/fs/time/io/hash.
  - External digest package.
- **Integration role**:
  - Contract layer shared by builder, reader, writer, gzip implementation, and tests.
  - Annotation constants connect estargz metadata into OCI image/layer metadata conventions.
- **Risks**:
  - Interface contracts are strict; custom compressors must preserve digest/TOC semantics or verification breaks.
  - `TOCEntry` contains runtime-only fields (`children`, `nextOffset`, `NumLink`) not serialized; misuse across serialization boundaries can cause subtle bugs.
  - Backward compatibility concerns around TOC schema extensions (e.g., fields like `InnerOffset`).
- **Study notes**:
  - Read this first before deeper code; it defines the mental model for offsets/chunks/digests.
  - Distinguish blob-level metadata (`TOCJSONDigestAnnotation`) from runtime convenience metadata (`StoreUncompressedSizeAnnotation`).

