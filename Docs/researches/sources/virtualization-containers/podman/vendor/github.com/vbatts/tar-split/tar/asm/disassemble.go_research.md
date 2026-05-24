# Research: sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go

Source group: `group-035515-cb10a2e5a360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/asm/README.md`
- **Purpose:** Design notes for tar archive assembly/disassembly behavior and edge cases.
- **Key concern:** Tar streams can contain multiple entries for the same path; “last entry wins” semantically, but earlier payloads still matter for byte-accurate reconstruction.
- **Important concept:** Reproducible reassembly may require **CAS-backed payload storage** keyed by checksum from `storage.Entity` for `storage.FileType`.
- **Integration role:** Explains why plain path-based file lookup (`path -> payload`) is insufficient for exact archive reproduction.
- **Risk noted in doc:** Without CAS, clobbered-path archives can reassemble incorrectly and fail signature/checksum validation.
- **Study notes:** Confirms this is a known limitation/roadmap area; check whether current callers accept non-support for clobbering path streams.

## `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/asm/assemble.go`
- **Purpose:** Reassembles a tar byte stream from tar-split metadata (`storage.Unpacker`) plus file payload backend (`storage.FileGetter`).
- **Important symbols/config:**
  - `NewOutputTarStream`: async pipe wrapper around `WriteOutputTarStream`.
  - `WriteOutputTarStream`: main loop over `up.Next()` entries.
  - `storage.SegmentType`: written directly to output writer.
  - `storage.FileType`: fetches payload by name via `fg.Get`, streams it, verifies CRC64.
  - `storage.CRCTable`: checksum table for integrity validation.
  - `byteBufferPool`: `sync.Pool` of 32 KiB buffers.
- **Dependencies:** `io.Pipe`, `io.MultiWriter`, `hash/crc64`, `storage` interfaces.
- **Integration role:** Produces byte-precise output by combining preserved raw segments with re-read file payloads and checksum checks.
- **Risks:**
  - `fg == nil || up == nil` returns `nil` error/reader behavior silently (easy misuse masking config bugs).
  - Integrity error lacks structured error type (string match required upstream).
  - `entry.Size == 0` skips payload read/verification by design.
- **Study notes:** Verify `storage.Entry.Payload` checksum format and `GetName()/SetName()` encoding behavior in `storage`.

## `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go`
- **Purpose:** Wraps an input tar stream, mirrors it to caller, and simultaneously disassembles metadata + file payloads into storage backends.
- **Important symbols/config:**
  - `runInputTarStream`: parses tar, writes `SegmentType` and `FileType` entries, stores file payload via `FilePutter`.
  - `tr.RawAccounting = true`: enables raw-byte extraction around headers/data.
  - EOF handling keeps terminal null blocks and then drains additional archive padding.
  - Padding drain uses `paddingChunkSize = 1 MiB` to avoid unbounded memory growth.
  - `newInputTarStreamCommon`: `io.Pipe` + `io.TeeReader` plumbing.
  - `NewInputTarStreamWithDone`: returns `io.ReadCloser` + `done <-chan error` for lifecycle control.
  - `NewInputTarStream`: deprecated due to goroutine lifecycle visibility limitations.
- **Dependencies:** `github.com/vbatts/tar-split/archive/tar`, `storage.Packer`, `storage.FilePutter`, pipe/tee concurrency patterns.
- **Integration role:** Core producer of tar-split metadata used later by assembler and header iterators.
- **Risks:**
  - Early close of returned reader intentionally causes goroutine failure (caller must handle `done` error).
  - Panic path rethrows after protocol cleanup; can still crash process (but avoids silent success).
  - Behavior depends on fully consuming stream to EOF for clean completion semantics.
- **Study notes:** Cross-check packer ordering guarantees and how `RawBytes()` boundaries map to `SegmentType` assumptions used elsewhere.

## `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/asm/doc.go`
- **Purpose:** Package-level API statement: streaming tar assembly/disassembly over `storage` pack/unpack and file put/get interfaces.
- **Integration role:** Establishes `asm` as orchestration layer, not storage implementation.
- **Study notes:** Minimal doc; real behavior/contracts are in `assemble.go` and `disassemble.go`.

## `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/tar/asm/iterate.go`
- **Purpose:** Iterates logical tar headers from tar-split entries without fully reassembling archive bytes.
- **Important symbols/config:**
  - `IterateHeaders(unpacker, handler)`.
  - Tracks `pendingPadding` using `tar.Reader.ExpectedPadding()`.
  - Parses each `SegmentType` payload with `tar.NewReader(bytes.NewReader(payload))`.
  - Ignores `FileType`; errors on unknown entry types.
- **Dependencies:** `archive/tar` reader behavior, strict assumptions about entry layout from `NewInputTarStreamWithDone`.
- **Integration role:** Lightweight metadata traversal utility (header-focused workflows).
- **Risks:**
  - Assumption-sensitive: if unpacker layout differs, parsing/padding checks can fail.
  - Consumes only one header per `SegmentType` payload by design assumption.
  - Final zero-block segment handling relies on `io.EOF`/unpacker progression.
- **Study notes:** Validate assumptions against actual packer output in tests; inspect extended-header (PAX/GNU) cases and multi-segment edge conditions.

