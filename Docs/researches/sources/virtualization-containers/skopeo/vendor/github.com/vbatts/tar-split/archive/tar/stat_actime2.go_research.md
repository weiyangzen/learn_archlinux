# Research: sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime2.go

Source group: `group-037428-deebe74d4f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/common.go`
- **Purpose:** Core tar domain model and validation logic (`Header`, type flags, PAX key constants, sparse-map helpers, header↔`os.FileInfo` bridging).
- **Important symbols/config:** `Header`, `allowedFormats()`, `FileInfoHeader`, `isHeaderOnlyType`, `validateSparseEntries`, `alignSparseEntries`, `invertSparseEntries`, error vars (`ErrHeader`, `ErrFieldTooLong`, etc.).
- **Dependencies:** Uses format primitives from `format.go` (`block`, `Format*`, `blockPadding`), string/number checks from `strconv.go` (`hasNUL`, `isASCII`, `fitsInOctal`, `fitsInBase256`, `formatPAXTime`), plus `os/path/time/reflect`.
- **Integration role:** Decides which tar format is legal per entry and generates required PAX records; used by writer path selection and reader consistency.
- **Risks:** Known UID/GID truncation risk on 32-bit; complex precedence (derived fields vs `PAXRecords` vs `Xattrs`); sparse write support is intentionally disabled (TODO block).
- **Study notes:** `allowedFormats()` is the key decision engine; track its bitmask narrowing (`mayOnlyBe`/`mustNotBe`) and why strings (`whyNoUSTAR` etc.) for error reasoning.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/format.go`
- **Purpose:** Low-level tar format definitions, wire layout constants, header block layout accessors, checksum and format detection.
- **Important symbols/config:** `Format` bitmask enum (`FormatUSTAR`, `FormatPAX`, `FormatGNU`), `blockSize=512`, `maxSpecialFileSize`, `GetFormat`, `SetFormat`, `ComputeChecksum`, `headerV7/headerGNU/headerUSTAR/headerSTAR`.
- **Dependencies:** `strings` only; consumed heavily by reader/writer/common.
- **Integration role:** Provides canonical binary offsets and format magic handling that all encode/decode paths rely on.
- **Risks:** Format detection can intentionally return unions (e.g., USTAR|PAX) until narrowed later; checksum accepts both unsigned and signed variants for compatibility.
- **Study notes:** Understand `block` view-casts first; everything else in reader/writer indexes fields through these typed slices.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/reader.go`
- **Purpose:** Streaming tar decoder with metadata-header handling (PAX, GNU longname/link), sparse-file decoding, and optional raw-byte accounting.
- **Important symbols/config:** `Reader.Next`, `readHeader`, `handleRegularFile`, `handleSparseFile`, `parsePAX`, `readGNUSparseMap*`, `RawAccounting`, `ExpectedPadding`, `RawBytes`.
- **Dependencies:** `format.go` block parsing, `common.go` type constants/sparse validators/errors, `strconv.go` PAX/time/numeric helpers, `io/bytes/strings/strconv/time`.
- **Integration role:** Main read path for tar-split’s vendored tar package; supports reconstruction-oriented mode via `RawAccounting`.
- **Risks:** Sparse parsing is complex and error-prone; `RawAccounting` can increase memory use; sticky error model means one non-EOF failure poisons subsequent reads.
- **Study notes:** `Next()` loop is meta-header aware; inspect order: drain previous payload/pad → read header → maybe parse meta file(s) → merge overlays → finalize file reader.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime1.go`
- **Purpose:** OS-specific accessors for atime/ctime (`linux/dragonfly/openbsd/solaris` build tags).
- **Important symbols/config:** `statAtime`, `statCtime`, using `Stat_t.Atim` and `Stat_t.Ctim`.
- **Dependencies:** `syscall`, `time`.
- **Integration role:** Plugs into `stat_unix.go` to enrich `Header.AccessTime`/`ChangeTime`.
- **Risks:** Tied to syscall struct field names; portability depends on build tags matching kernel ABI.
- **Study notes:** Minimal shim file; behavior differences are compile-time selected.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime2.go`
- **Purpose:** BSD/macOS variant of atime/ctime extraction (`darwin/freebsd/netbsd`).
- **Important symbols/config:** `statAtime`, `statCtime`, using `Atimespec`/`Ctimespec`.
- **Dependencies:** `syscall`, `time`.
- **Integration role:** Same hook contract as `stat_actime1.go`, different syscall field mapping.
- **Risks:** Same ABI-compat risk if platform struct definitions change.
- **Study notes:** Confirms package supports multiple Unix stat layouts without runtime branching.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/stat_unix.go`
- **Purpose:** Unix `sysStat` implementation that enriches tar headers from filesystem metadata.
- **Important symbols/config:** `init(){sysStat=statUnix}`, `statUnix`, `userMap/groupMap` caches, GOOS-specific device major/minor extraction.
- **Dependencies:** `os`, `os/user`, `runtime`, `strconv`, `sync`, `syscall`, and `statAtime/statCtime` shims.
- **Integration role:** Called from `FileInfoHeader` to populate UID/GID/uname/gname/timestamps/device numbers.
- **Risks:** Username/groupname caches can become stale after OS renames; `os/user` lookups are best-effort and may fail in restricted/cgo-off environments; Solaris dev number extraction TODO remains.
- **Study notes:** This is metadata enrichment only; writer still validates encoding feasibility later via `allowedFormats()`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/strconv.go`
- **Purpose:** Shared parsing/formatting utilities for tar fields (C-strings, octal/base256 numerics, PAX records/timestamps).
- **Important symbols/config:** `parser`/`formatter`, `parseNumeric` + `formatNumeric`, `fitsInOctal`, `fitsInBase256`, `parsePAXTime`, `formatPAXTime`, `parsePAXRecord`, `formatPAXRecord`, `validPAXRecord`.
- **Dependencies:** `bytes`, `strconv`, `strings`, `time`, `fmt`.
- **Integration role:** Central codec layer used by both header decode (`reader.go`) and encode (`writer.go`/`common.go`).
- **Risks:** Liberal parsing for compatibility may accept non-ideal inputs; base256/octal edge handling must stay aligned with tar ecosystem behavior.
- **Study notes:** Overflow protections are explicit and worth tracing; PAX record length recalculation logic avoids off-by-one mistakes in serialized records.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/vbatts/tar-split/archive/tar/writer.go`
- **Purpose:** Streaming tar encoder with automatic format selection and support for USTAR/PAX/GNU header emission.
- **Important symbols/config:** `Writer.WriteHeader`, `Flush`, `Close`, `writeUSTARHeader`, `writePAXHeader`, `writeGNUHeader`, `templateV7Plus`, `writeRawFile`, `splitUSTARPath`, `regFileWriter`.
- **Dependencies:** `common.go` (`allowedFormats`, type flags, errors), `format.go` (`block`, constants), `strconv.go` formatters/PAX helpers, plus `io/sort/path/strings/time`.
- **Integration role:** Primary archive creation path; emits meta-headers (PAX/GNU longname) as needed and enforces per-entry size contract.
- **Risks:** Sparse writer structs exist but main sparse support is TODO-disabled in header writing paths; shallow-copied header maps require care if caller mutates concurrently; wrong `Header.Size` causes write contract errors (`ErrWriteTooLong`).
- **Study notes:** Format decision order is USTAR → PAX → GNU after `allowedFormats()`; default behavior rounds `ModTime` to seconds unless format is explicitly set, to avoid unnecessary PAX inflation.

