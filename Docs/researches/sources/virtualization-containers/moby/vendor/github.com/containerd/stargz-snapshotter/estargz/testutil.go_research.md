# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/testutil.go

Source group: `group-033242-2cf97a8a383c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/LICENSE`
- **Purpose:** Apache License 2.0 terms for this vendored `estargz` code.
- **Important terms/config:** Grants copyright + patent rights, requires license/notice retention on redistribution, requires marking modified files, includes patent-termination clause on litigation, disclaims warranty/liability.
- **Dependencies:** Legal dependency only (no code dependency).
- **Integration role:** Governs how Moby can vendor, modify, and redistribute this package.
- **Risks:** Compliance risk if NOTICE/attribution handling is missed in redistribution pipelines.
- **Study notes:** Source files also include separate Go Authors BSD notice headers; check repository-level third-party notice aggregation.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/build.go`
- **Purpose:** High-level eStargz builder from input tar/gzip/zstd blobs, including file prioritization and parallel sub-blob assembly.
- **Important symbols/config:** `Build`, `Blob` (`DiffID`, `TOCDigest`, `UncompressedSize`), option set (`WithChunkSize`, `WithCompression`, `WithMinChunkSize`, `WithPrioritizedFiles`, `WithContext`, `WithGzipHelperFunc`), `sortEntries`, `moveRec`, `decompressBlob`, `closeWithCombine`.
- **Dependencies:** stdlib tar/gzip/io/sync/context; `zstd`; `errgroup`; OCI `go-digest`; internal `errorutil`; internal writer/compression abstractions.
- **Integration role:** Main conversion path used to “stargzify” layers and emit metadata needed for lazy pulling and verification.
- **Risks:** Full decompression-to-temp-file can be disk-heavy; `UncompressedSize` is invalid until full stream read completes; priority recursion can fail on missing paths unless `WithAllowPrioritizeNotFound`; concurrency/cancellation correctness depends on temp cleanup path.
- **Study notes:** Inserts `.prefetch.landmark`/`.no.prefetch.landmark`; `MinChunkSize` disables parallel tar partitioning by forcing single-part processing.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/estargz.go`
- **Purpose:** Core read/write runtime: open/parse eStargz, random file access by chunk, TOC verification, and writer-side tar append/chunk emission.
- **Important symbols/config:** `Reader`, `Open` + options (`WithTOCOffset`, `WithDecompressors`, `WithTelemetry`), `VerifyTOC`, `Verifiers`, `ChunkEntryForOffset`, `OpenFile`; `Writer`, `AppendTar`, `AppendTarLossLess`, `Close`, `Unpack`.
- **Dependencies:** stdlib gzip/hash/bufio/sort/time; `tar-split/archive/tar`; OCI `go-digest`; internal `errorutil`.
- **Integration role:** Runtime path for lazy reads and integrity checks; build path for producing TOC/chunk structure consumed by snapshotters.
- **Risks:** Complex chunk/offset math in `fileReader.ReadAt` is correctness-sensitive; hardlink source resolution can fail if TOC inconsistent; lossless mode intentionally rejects pre-existing TOC tar entry; malformed metadata can surface late at read time.
- **Study notes:** `initFields` reconstructs implicit dirs/children and link counts; telemetry hooks separate footer fetch, TOC fetch, TOC deserialize latency.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/gzip.go`
- **Purpose:** Default gzip-based `Compression` implementation, including TOC+footer writing and footer/TOC parsing (current and legacy format).
- **Important symbols/config:** `GzipCompressor`, `GzipDecompressor`, `LegacyGzipDecompressor`, `newGzipCompressionWithLevel`, `gzipFooterBytes`, `parseTOCEStargz`, `decompressTOCEStargz`.
- **Dependencies:** stdlib tar/gzip/json/binary; OCI `go-digest`.
- **Integration role:** Default codec used by `Build`, `Writer`, `Open`; preserves backward compatibility with legacy 47-byte footer.
- **Risks:** Footer parsing assumes expected `Extra` layout; malformed but length-valid inputs may trigger parser fragility; strict footer-size constants are format-critical.
- **Study notes:** Footer encodes TOC offset in gzip `Extra` subfield (`SG` + `%016xSTARGZ`); TOC digest is digest of TOC JSON bytes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/testutil.go`
- **Purpose:** Shared test harness validating build/open/verify behavior across compression implementations and source tar variants.
- **Important symbols/config:** `TestingController`, `CompressionTestSuite`, `testBuild`, `testDigestAndVerify`, `testWriteAndOpen`, many `stargzCheck` helpers, TOC rewrite/negative tests.
- **Dependencies:** stdlib tar/gzip/crypto/rand/reflect; `zstd`; OCI `go-digest`; internal `errorutil`.
- **Integration role:** Ensures compatibility for pluggable compressors and guards chunk/digest/link/xattr/owner/stream semantics.
- **Risks:** Very large Cartesian test matrix (compression × prefix × tar format × options) can be slow/flaky in constrained CI; random payload generation cost; some checks marked TODO.
- **Study notes:** Explicitly validates stream boundaries, TOC digest consistency, verifier failure on tampered content, and lossless-mode tar-byte preservation.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/stargz-snapshotter/estargz/types.go`
- **Purpose:** Canonical constants, TOC model, and compressor/decompressor interfaces used across the package.
- **Important symbols/config:** `TOCTarName`, `FooterSize`, `legacyFooterSize`, annotation keys, landmark names; `JTOC`, `TOCEntry`, `TOCEntryVerifier`, `Compression`/`Compressor`/`Decompressor` interfaces.
- **Dependencies:** stdlib tar/io/os/path/time/hash; OCI `go-digest`.
- **Integration role:** Contract layer binding writer, reader, footer parser, and verifier semantics.
- **Risks:** Interface contract is strict: footer parsing, TOC digest generation, and decompression behavior must align exactly across implementations; TOC field semantics (`Offset`, `InnerOffset`, `ChunkDigest`) are easy to misuse.
- **Study notes:** `TOCEntry.Stat()` maps tar mode bits into `os.FileMode`; `NumLink`/children are runtime-derived, not serialized.

