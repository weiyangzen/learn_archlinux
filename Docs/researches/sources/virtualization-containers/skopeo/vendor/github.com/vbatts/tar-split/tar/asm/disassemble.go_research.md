# Research: sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go

Source group: `group-037429-e6bb2e90551b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/asm/README.md`
- **Purpose**: Design notes for `asm` tar assembly/disassembly behavior and edge cases (especially duplicate paths in tar streams).
- **Important symbols/configuration**:
  - `storage.Entity` with `storage.FileType` checksum linkage is called out as the anchor for safe reassembly.
  - Proposed CAS/look-aside storage for clobbered path payloads.
- **Dependencies**: Conceptually depends on `github.com/vbatts/tar-split/tar/storage` metadata model.
- **Integration role**: Documents correctness constraints that impact how `assemble.go` and `disassemble.go` should preserve byte-accurate archives.
- **Risks**:
  - Duplicate-path tar entries (“last wins”) can make naive path-based payload retrieval reconstruct incorrect historical entries.
  - Without CAS/versioning, signature/checksum validation may fail after reassembly.
- **Study notes**:
  - Current text suggests duplicate-path support may be deferred; verify actual runtime behavior against this design intent.
  - If reproducibility is required, check whether upstream storage backend preserves multiple payload versions per logical path.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/asm/assemble.go`
- **Purpose**: Rebuild a tar byte stream from tar-split metadata (`Unpacker`) plus stored file payloads (`FileGetter`).
- **Important symbols/configuration**:
  - `NewOutputTarStream`: async pipe-based streaming API.
  - `WriteOutputTarStream`: core assembly loop.
  - `storage.SegmentType`: raw tar bytes written directly.
  - `storage.FileType`: fetch file payload by name, stream to output, verify CRC64 against recorded checksum.
  - `crc64.New(storage.CRCTable)`, `io.MultiWriter`, `copyWithBuffer`, `byteBufferPool` (32 KiB).
- **Dependencies**:
  - `github.com/vbatts/tar-split/tar/storage`
  - Go `io`, `hash/crc64`, `sync.Pool`, `bytes`.
- **Integration role**:
  - Final stage of tar-split round-trip: emits exact mixed sequence of raw segments + file contents, with integrity checking.
- **Risks**:
  - `fg == nil || up == nil` returns `nil` error in writer path (silent no-op); can mask caller bugs.
  - File handle close is manual; non-happy-paths are mostly handled, but correctness relies on each error branch.
  - Name-based `Get(entry.GetName())` is vulnerable to duplicate-path ambiguity unless storage layer versions payloads.
- **Study notes**:
  - CRC validation is per-file and hard-fails stream on mismatch (good integrity gate).
  - `sync.Pool` buffer reuse limits allocations during large archive assembly.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/asm/disassemble.go`
- **Purpose**: Split an input tar stream into tar-split metadata entries and optional stored file payloads, while passing the same stream through to caller.
- **Important symbols/configuration**:
  - `runInputTarStream`: tar parsing + metadata/file recording core.
  - `runInputTarStreamGoroutine`: goroutine protocol wrapper (close pipe, done signaling, panic-safe error semantics).
  - `newInputTarStreamCommon`: `io.Pipe` + `io.TeeReader` plumbing.
  - `NewInputTarStream` (deprecated) vs `NewInputTarStreamWithDone` (abort/wait-safe API).
  - `tr.RawAccounting = true` and `tr.RawBytes()` to preserve raw tar segments.
  - Drains extra trailing padding in 1 MiB chunks (`paddingChunkSize`) to avoid huge allocations.
- **Dependencies**:
  - `github.com/vbatts/tar-split/archive/tar`
  - `github.com/vbatts/tar-split/tar/storage`
  - Go `io`, `errors`.
- **Integration role**:
  - Entry point for generating deterministic tar-split metadata from live tar streams; feeds data consumed later by assembly and header iteration.
- **Risks**:
  - Early consumer close intentionally yields goroutine error via pipe failure; callers must handle done-channel error.
  - Deprecated API can leave lifecycle ambiguity; with-done variant should be preferred in integrations.
  - Correctness depends on `RawBytes()` boundaries and consistent packer behavior.
- **Study notes**:
  - File entries are recorded even for zero-size files (metadata completeness).
  - Nil `FilePutter` is replaced with discard implementation so checksum/stream accounting still runs.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/asm/doc.go`
- **Purpose**: Package-level contract: `asm` provides streaming tar assembly/disassembly APIs over tar-split storage abstractions.
- **Important symbols/configuration**:
  - Highlights pairing of metadata pack/unpack plus payload get/put interfaces.
- **Dependencies**: References `github.com/vbatts/tar-split/tar/storage`.
- **Integration role**: Canonical package description for consumers and generated docs.
- **Risks**: Minimal; purely descriptive, but does not document newer done-channel lifecycle semantics.
- **Study notes**: Use alongside `disassemble.go` comments for up-to-date API usage (`NewInputTarStreamWithDone`).

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/tar/asm/iterate.go`
- **Purpose**: Iterate tar headers from tar-split metadata without reconstructing full archives, invoking a caller handler per header.
- **Important symbols/configuration**:
  - `IterateHeaders(unpacker, handler)`.
  - Internal assumptions about entry layout produced by `NewInputTarStreamWithDone`.
  - `pendingPadding` + `tr.ExpectedPadding()` to skip file-content alignment bytes in subsequent segments.
  - Uses `tar.NewReader(bytes.NewReader(payload))` per segment.
- **Dependencies**:
  - `github.com/vbatts/tar-split/archive/tar`
  - `github.com/vbatts/tar-split/tar/storage`
  - Go `bytes`, `io`, `fmt`.
- **Integration role**:
  - Lightweight inspection path for metadata consumers (e.g., listing/manipulating headers) without full assembly.
- **Risks**:
  - Strong coupling to disassembler output shape; if entry segmentation changes, parsing can break.
  - Returns error on unexpected entry type or insufficient padding bytes (strict but potentially brittle to malformed data).
  - Ignores `FileType` payload content by design.
- **Study notes**:
  - End-of-archive zero blocks can appear as pure `SegmentType` entries and are tolerated.
  - Handler errors are propagated directly, so callers can short-circuit traversal.

