# Research: sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go

Source group: `group-027854-a0e4b7b58883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/asm/README.md`
- **Purpose**: Design notes for `asm` tar assembly/disassembly, especially correctness limits around duplicate file paths in tar streams.
- **Important concepts/config**: `storage.Entity` with `storage.FileType` checksum linkage; proposed CAS/lookup side storage for clobbered payload versions.
- **Dependencies**: Conceptually tied to `tar/storage` metadata model and checksum-based payload retrieval.
- **Integration role**: Documents a known fidelity gap that affects whether reassembled tar output can be byte-accurate for archives containing repeated path entries.
- **Risks**: Without CAS/versioned payload retention, duplicate-path archives can collapse to one payload when reassembled from relative paths, breaking signature/checksum reproducibility.
- **Study notes**: Explicitly frames duplicate-path support as optional/future; current safe stance can be “don’t support clobbering-path streams” and treat mismatch as untrusted output.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/asm/assemble.go`
- **Purpose**: Reassembles a tar byte stream from tar-split metadata (`Unpacker`) plus file payload source (`FileGetter`).
- **Important symbols/configuration**:
  - `NewOutputTarStream`: pipe-based async wrapper returning `io.ReadCloser`.
  - `WriteOutputTarStream`: core loop over `up.Next()` entries.
  - `storage.SegmentType`: raw tar bytes written directly.
  - `storage.FileType`: file payload streamed from `fg.Get(name)` and CRC64-validated against stored checksum (`entry.Payload`).
  - `byteBufferPool` (32 KiB) + `copyWithBuffer` for controlled allocation/perf.
- **Dependencies**: `tar/storage` interfaces/types, `hash/crc64`, `io.Pipe`, and `storage.CRCTable`.
- **Integration role**: “Assembler” half of tar-split pipeline; consumes metadata created during disassembly and validates file integrity during reconstruction.
- **Risks**:
  - Nil interfaces return `nil` error/no-op in `WriteOutputTarStream` (easy to miss misconfiguration).
  - CRC mismatch error lacks richer typed context.
  - File handle close paths are manual; mostly handled but worth auditing under all early-return branches.
- **Study notes**: Integrity check is payload-only CRC, not full tar record hash; raw segment replay is what preserves header/format fidelity.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go`
- **Purpose**: Reads an input tar stream once, forwards it to caller, and simultaneously records tar-split metadata plus optional file payload storage.
- **Important symbols/configuration**:
  - `NewInputTarStream(r, p, fp)`: returns mirrored reader via `io.Pipe`.
  - `io.TeeReader(r, pW)`: allows parser goroutine and caller to share stream.
  - `tar.NewReader(...); RawAccounting = true`: captures raw bytes around entries.
  - `storage.NewDiscardFilePutter()` fallback when `fp == nil` (still computes checksums).
  - Adds `SegmentType` entries for raw segments and `FileType` entries (including zero-size files).
  - Post-EOF padding scan with `paddingChunkSize = 1 MiB` to avoid huge in-memory reads.
- **Dependencies**: Forked `github.com/vbatts/tar-split/archive/tar`, `tar/storage`, `io` primitives.
- **Integration role**: “Disassembler” half; creates the metadata and checksums that enable later precise reassembly and header iteration.
- **Risks**:
  - Correctness depends on consumer reading returned stream; backpressure can stall goroutine/pipe.
  - Large trailing junk/padding is consumed and stored as segments (intentional, but storage growth risk).
  - Error propagation relies on pipe close-with-error; downstream must check read errors.
- **Study notes**: Non-UTF8 filename handling is preserved via `entry.SetName(hdr.Name)`; this is important for exact tar metadata round-trip.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/asm/doc.go`
- **Purpose**: Package-level documentation for streaming tar assembly/disassembly API.
- **Important symbols/configuration**: Highlights split responsibilities: `storage` pack/unpack metadata and file payload get/put implementations.
- **Dependencies**: Purely descriptive, but points to `github.com/vbatts/tar-split/tar/storage`.
- **Integration role**: Defines module contract at high level for callers integrating tar-split workflows.
- **Risks**: Minimal; documentation is concise and omits behavioral edge cases (duplicate paths, padding handling).
- **Study notes**: Use as entry point, then jump to `assemble.go`/`disassemble.go` for operational semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/tar/asm/iterate.go`
- **Purpose**: Utility to iterate tar headers from tar-split metadata without reconstructing full archive stream.
- **Important symbols/configuration**:
  - `IterateHeaders(unpacker, handler)` processes `SegmentType` entries as synthetic tar byte slices.
  - Assumes specific `NewInputTarStream` emission pattern (documented inline).
  - `pendingPadding` + `tr.ExpectedPadding()` tracks file-block padding between headers.
  - Ignores `FileType`; errors on unknown entry types.
- **Dependencies**: `bytes`, forked `archive/tar` reader, `tar/storage` entry stream.
- **Integration role**: Fast metadata traversal path for consumers that need header inspection/transforms over tar-split records.
- **Risks**:
  - Tight coupling to producer invariants; alternative packers or changed emission layout can break parsing assumptions.
  - If padding expectations desync, function fails hard with explicit error.
  - Only first header per segment payload is used; relies on “one header per segment” invariant.
- **Study notes**: This is intentionally not a generic tar decoder; it is a tar-split-aware iterator optimized for current segment layout guarantees.

