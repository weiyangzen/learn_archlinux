# Research: sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/testutil.go

Source group: `group-037251-98674bb2e5c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/LICENSE`
- **Purpose**: Declares Apache License 2.0 terms for this vendored `estargz` code.
- **Important symbols/configuration**: Defines legal terms (`Work`, `Derivative Works`, `Contribution`), grants copyright + patent rights, and redistribution conditions (must keep license/notice/attribution, mark modifications).
- **Dependencies**: None (legal text).
- **Integration role**: Governs reuse/compliance obligations for this subtree inside `skopeo` vendor code.
- **Risks**:
  - Redistribution non-compliance risk if NOTICE/license retention is skipped.
  - Patent grant termination risk if patent litigation is initiated (Section 3).
- **Study notes**: Track whether upstream includes a `NOTICE` file and ensure packaging keeps required notices.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/build.go`
- **Purpose**: Builds eStargz blobs from tar/gzip/zstd/plain tar inputs, optionally reorders prioritized files, parallelizes chunk generation, and computes TOC digest + DiffID metadata.
- **Important symbols/configuration**:
  - `Build(...)` main pipeline.
  - Build options: `WithChunkSize`, `WithCompressionLevel`, `WithCompression`, `WithPrioritizedFiles`, `WithAllowPrioritizeNotFound`, `WithMinChunkSize`, `WithContext`, `WithGzipHelperFunc`.
  - `Blob` (streaming output + `DiffID`, `TOCDigest`, `UncompressedSize`).
  - Sorting/rewrite helpers: `sortEntries`, `moveRec`, `divideEntries`, `readerFromEntries`.
  - Temp lifecycle: `tempFiles`, `CleanupAll`.
  - Input format detection/decompression: `decompressBlob`.
- **Dependencies**:
  - Internal: `Writer`/TOC types in same package, `errorutil.Aggregate`.
  - External: `archive/tar`, `compress/gzip`, `klauspost/compress/zstd`, `opencontainers/go-digest`, `x/sync/errgroup`.
- **Integration role**: Conversion entrypoint used by higher layers that need optimized lazy-pull-friendly layers; injects prefetch landmarks and preserves verifiability data.
- **Risks**:
  - Temp-file heavy flow may increase disk I/O and space pressure on large layers.
  - `MinChunkSize` changes TOC semantics; older readers may not understand added TOC property.
  - Context cancellation cleanup is async; caller must still close returned readers.
  - Prioritized file paths must normalize correctly; missing files can fail unless explicitly allowed.
- **Study notes**: Follow `Build -> sortEntries -> parallel Writer.AppendTar -> closeWithCombine` and the separate goroutine that computes DiffID/uncompressed size from the combined stream.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/estargz.go`
- **Purpose**: Core read/write logic for eStargz: open/parse TOC, random-access file reads, chunk lookup, verification helpers, tar append/chunking writer, and unpacking.
- **Important symbols/configuration**:
  - Reader side: `Reader`, `Open`, `OpenFooter`, `Lookup`, `OpenFile`, `ChunkEntryForOffset`, `VerifyTOC`, `Verifiers`, `Telemetry`.
  - Writer side: `Writer`, `NewWriter*`, `AppendTar`, `AppendTarLossLess`, `Close`, chunk boundary logic (`ChunkSize`, `MinChunkSize`, `needsOpenGz`).
  - Internal indexing/init: `initFields`, `getOrCreateDir`, `getSource`, `parseTOC`.
  - Utility: `cleanEntryName`, `formatModtime`, `isGzip`.
- **Dependencies**:
  - Internal: TOC types and compression interfaces from `types.go`, error aggregation package.
  - External: gzip, sha256, tar-split tar reader/writer, digest library.
- **Integration role**: This is the package’s operational center: layer creation with chunk metadata + runtime random-access reads and integrity verification.
- **Risks**:
  - Random `ReadAt` requires decompress-and-skip within gzip streams; hot random reads can be CPU-heavy.
  - `AppendTarLossLess` rejects pre-existing TOC entry (`stargz.index.json`), so callers must sanitize stargz inputs first.
  - Verification depends on chunk digest completeness; malformed TOC leads to hard failures.
- **Study notes**: Understand `initFields` carefully; it reconstructs implied directory graph, link counts, chunk maps, and next offsets that many APIs depend on.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/gzip.go`
- **Purpose**: Gzip-specific `Compression` implementation: stream writer, TOC+footer emission, footer parsing, TOC decompression/parsing, and legacy footer compatibility.
- **Important symbols/configuration**:
  - `GzipCompressor`, `GzipDecompressor`, `LegacyGzipDecompressor`, combined `gzipCompression`.
  - `WriteTOCAndFooter` writes TOC as tar entry `stargz.index.json` then appends 51-byte footer.
  - `gzipFooterBytes` embeds TOC offset via gzip extra field (`SG` + `%016xSTARGZ`).
  - Constants consumed from `types.go`: `FooterSize`, `legacyFooterSize`.
- **Dependencies**: `compress/gzip`, `archive/tar`, `encoding/json`, `encoding/binary`, `opencontainers/go-digest`.
- **Integration role**: Default codec path used by `Build`, `Writer`, and `Open`; also supports backward-compat parsing for legacy stargz footers.
- **Risks**:
  - Footer parser is strict on format/length; non-conforming blobs fail open.
  - Footer generation assumes `gzip.NoCompression` to guarantee exact 51 bytes; changes can break parser assumptions.
- **Study notes**: Footer and TOC digest contract here must stay consistent with generic `Decompressor/Compressor` interfaces in `types.go`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/testutil.go`
- **Purpose**: Extensive reusable test harness for validating build/open/verify behavior across compressors, tar formats, path prefixes, chunk policies, and failure scenarios.
- **Important symbols/configuration**:
  - Harness interfaces: `TestingT`, `Runner`, `TestRunner`, `TestingController`.
  - Suites: `CompressionTestSuite`, `testBuild`, `testDigestAndVerify`, `testWriteAndOpen`.
  - Validation helpers: `checkStargzTOC`, `checkVerifyTOC`, invalid TOC/content mutation checks, stream-count checks.
  - Tar fixture DSL: `file`, `dir`, `symlink`, `link`, `chardev`, `blockdev`, `fifo`, `regDigest`, `buildTar`.
  - Telemetry checks: `newCalledTelemetry`.
- **Dependencies**:
  - Internal package APIs (`Build`, `Open`, `Writer`, `TOCEntry` etc.).
  - External: gzip/zstd, digest libs, tar stdlib + tar-split, crypto random/sha.
- **Integration role**: Defines expected invariants for compatibility and integrity; useful as executable spec for chunking, TOC semantics, and verification pathways.
- **Risks**:
  - Broad combinatorial matrix can be expensive and may hide flaky cases if environment is constrained.
  - Some checks compare complex structures directly; small upstream behavior changes can cause brittle failures.
- **Study notes**: Start from `CompressionTestSuite` and map each check helper to a production invariant (stream layout, digest correctness, lossless mode behavior, hardlink resolution).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/types.go`
- **Purpose**: Defines core data model and interfaces for eStargz metadata, verification, compression/decompression abstraction, and key format constants.
- **Important symbols/configuration**:
  - Format constants: `TOCTarName`, `FooterSize`, `legacyFooterSize`, annotations, prefetch landmark names.
  - Metadata structs: `JTOC`, `TOCEntry` (offsets, chunk fields, digest fields, ownership, xattrs, links, runtime-only fields).
  - APIs: `TOCEntry` helpers (`Stat`, `ForeachChild`, `LookupChild`, `NextOffset`, `isDataType`).
  - Extensibility interfaces: `Compression`, `Compressor`, `Decompressor`, `TOCEntryVerifier`, `WriteFlushCloser`.
- **Dependencies**: stdlib tar/io/os/time/hash/path plus `opencontainers/go-digest`.
- **Integration role**: Contract layer used by all implementation files; defines what a compliant compressor/decompressor must provide and how TOC entries are interpreted.
- **Risks**:
  - Runtime-only fields (`children`, `nextOffset`, `NumLink`, `chunkTopIndex`) are not serialized; misuse before initialization can break behavior.
  - Annotation constants must match external consumers exactly.
- **Study notes**: Treat this file as the schema/spec; then read `estargz.go`/`build.go` to see when each field is populated and trusted.

