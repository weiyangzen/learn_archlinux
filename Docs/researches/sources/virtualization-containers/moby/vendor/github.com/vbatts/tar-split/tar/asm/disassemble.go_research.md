# Research: sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go

Source group: `group-034053-38f5d4ff6985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/asm/README.md`
- **Purpose**: Design notes for tar assembly/disassembly behavior and correctness constraints, especially around duplicate paths in tar streams.
- **Important concepts**:
  - `storage.Entity` of `storage.FileType` should ideally map to content-addressed payloads.
  - Tar allows multiple records for the same path; last entry wins at extraction time.
- **Integration role**: Documents a key edge case affecting fidelity of reconstructing original tar streams from metadata + file store.
- **Risks**:
  - Without CAS/versions, reassembly can silently lose earlier payload variants for clobbered paths.
  - Reassembled archive may differ from source and fail signature/checksum expectations.
- **Study notes**:
  - Two strategies are proposed: preserve old payloads in a look-aside CAS (`clobbered/path/to/file.[0-N]`) or explicitly not support clobbering-path tar streams (defer as future feature).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/asm/assemble.go`
- **Purpose**: Reconstruct tar byte stream from tar-split metadata (`Unpacker`) plus stored file payloads (`FileGetter`).
- **Important symbols/config**:
  - `NewOutputTarStream`: returns `io.ReadCloser` backed by `io.Pipe`; runs assembly in goroutine.
  - `WriteOutputTarStream`: core loop over `up.Next()` entries.
  - `storage.SegmentType`: raw tar bytes written directly.
  - `storage.FileType`: payload fetched by name via `fg.Get`, copied to output, CRC64 validated.
  - `storage.CRCTable`, `crc64.New(...)`: checksum verification.
  - `byteBufferPool` (`32*1024`) and `copyWithBuffer`: buffered copy reuse.
- **Dependencies**:
  - `github.com/vbatts/tar-split/tar/storage` interfaces/types.
  - Go stdlib `io`, `hash/crc64`, `sync`, `bytes`, `fmt`.
- **Integration role**: Output-side half of tar-split pipeline; ensures stream fidelity by combining raw segments with file content and checksum checks.
- **Risks**:
  - Nil `fg`/`up` returns `nil`/no-op error, which can hide misuse.
  - Checksum failure error lacks rich typed context.
  - File handle close path is manual; mostly handled, but depends on callers honoring interfaces.
- **Study notes**:
  - Validation compares computed CRC64 against `entry.Payload` for each non-empty file.
  - `SegmentType` preserves structural tar bytes; `FileType` restores actual file contents.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go`
- **Purpose**: Split an input tar stream into tar-split metadata entries and file payload storage while still exposing the original stream to caller.
- **Important symbols/config**:
  - `runInputTarStreamGoroutine`: goroutine protocol wrapper; guarantees pipe close + optional done signal; panic-safe cleanup then rethrow.
  - `runInputTarStream`: core parsing with `tar.NewReader`; `RawAccounting = true` to capture raw segment bytes.
  - `newInputTarStreamCommon`: shared pipe/tee wiring for old/new APIs.
  - `NewInputTarStream`: deprecated API (no done channel; leak/coordination caveats).
  - `NewInputTarStreamWithDone`: preferred API returning `io.ReadCloser` + `done <-chan error`.
  - Padding handling:
    - captures `tr.RawBytes()` around headers/files.
    - drains extra archive tail padding in `1 MiB` chunks (`paddingChunkSize`) to avoid huge allocations.
- **Dependencies**:
  - `github.com/vbatts/tar-split/archive/tar` (custom tar reader with raw accounting).
  - `github.com/vbatts/tar-split/tar/storage` (`Packer`, `FilePutter`, entries).
  - Go stdlib `io`, `errors`.
- **Integration role**: Input-side half of tar-split pipeline; records enough structure + checksums/payload references to enable later precise assembly.
- **Risks**:
  - Early close of returned reader intentionally triggers goroutine failure path; callers must expect non-nil `done` error.
  - Deprecated API can leave background goroutine lifecycle ambiguous for aborting consumers.
  - Correctness depends on `FilePutter`/`Packer` implementations being consistent and durable.
- **Study notes**:
  - Zero-size files still emit `FileType` entry (with no payload checksum bytes).
  - `SetName` is used for non-UTF8-safe header name marshalling.
  - Nil `FilePutter` is replaced by `storage.NewDiscardFilePutter()`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/asm/doc.go`
- **Purpose**: Package-level documentation for `asm`.
- **Important symbols/config**:
  - Defines package scope: streaming tar assembly/disassembly APIs.
  - Highlights dependence on `tar/storage` for metadata pack/unpack and payload put/get.
- **Dependencies**: Documentation-only, but points directly to storage abstractions as core contract.
- **Integration role**: High-level entrypoint doc for developers consuming package APIs.
- **Risks**: Minimal; brief doc may omit newer lifecycle details (e.g., done-channel semantics).
- **Study notes**: Use this as conceptual map; implementation details live in `assemble.go` and `disassemble.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/tar/asm/iterate.go`
- **Purpose**: Iterate tar headers from tar-split metadata stream without reconstructing full tar file.
- **Important symbols/config**:
  - `IterateHeaders(unpacker, handler)`: main API.
  - Assumes `SegmentType` boundaries produced by `NewInputTarStreamWithDone`.
  - Tracks `pendingPadding` using `tar.Reader.ExpectedPadding()` to skip prior file padding before decoding next header from segment payload.
  - Ignores `FileType` entries; errors on unknown entry types.
- **Dependencies**:
  - `github.com/vbatts/tar-split/archive/tar`
  - `github.com/vbatts/tar-split/tar/storage`
  - Go stdlib `bytes`, `io`, `fmt`
- **Integration role**: Lightweight metadata traversal utility for consumers needing header inspection/filtering logic.
- **Risks**:
  - Tight coupling to segment-layout assumptions; malformed or differently-produced tar-split streams may fail.
  - If padding expectations mismatch actual segment sizes, returns explicit error.
- **Study notes**:
  - End-of-stream behavior is unpacker-driven (`io.EOF` from `unpacker.Next()`), not inferred solely from tar decode EOF inside a segment.

