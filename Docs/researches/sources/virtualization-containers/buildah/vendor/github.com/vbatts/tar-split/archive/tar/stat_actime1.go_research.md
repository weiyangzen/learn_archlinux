# Research: sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime1.go

Source group: `group-027853-f57fc8c04b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/common.go`
- **Purpose:** Core shared types and validation for tar headers: `Header`, typeflag constants, PAX key constants, format eligibility (`allowedFormats`), sparse-map helpers, and `os.FileInfo` interop.
- **Important symbols/configuration:** `Header`, `ErrHeader`/`ErrFieldTooLong`/`ErrWriteTooLong`, `Type*` flags, PAX key constants (`paxPath`, `paxGNUSparse*`), `basicKeys`, `sysStat` hook, Unix mode constants (`c_IS*`).
- **Dependencies:** Uses helpers from `format.go` (`block`, `blockPadding`, `Format*`) and `strconv.go` (`isASCII`, `hasNUL`, numeric-fit/time formatting helpers, PAX validation).
- **Integration role:** This is the decision layer that both reader and writer rely on to map archive metadata to/from a normalized `Header`, especially format selection and PAX augmentation.
- **Risks:** Explicit UID/GID truncation risk on 32-bit; strict header checks can reject borderline archives; TypeXGlobalHeader restrictions are easy to violate; sparse support paths are mostly disabled in writer-side TODO blocks.
- **Study notes:** Focus on `allowedFormats()` flow and why it builds `paxHdrs` as a side effect; read `FileInfoHeader` carefully for behavior differences between OS `FileInfo` and header-derived `FileInfo`.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/format.go`
- **Purpose:** Defines tar format model (`Format` bitmask), on-disk header block layout accessors (V7/USTAR/GNU/STAR), checksum logic, and magic/version detection.
- **Important symbols/configuration:** `FormatUnknown`, `FormatUSTAR`, `FormatPAX`, `FormatGNU`, `blockSize=512`, `maxSpecialFileSize=1<<20`, `GetFormat`, `SetFormat`, `ComputeChecksum`.
- **Dependencies:** Used directly by reader/writer/common for format detection, encoding, and block field access.
- **Integration role:** Low-level binary contract for all tar header read/write operations.
- **Risks:** Format detection depends on checksum + magic bytes; malformed-but-common archives may fall back to V7/unknown. `SetFormat` panics on invalid format bit combinations.
- **Study notes:** Understand bitmask semantics (`mayBe/mayOnlyBe/mustNotBe`) because higher layers use them for negotiated format selection.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/reader.go`
- **Purpose:** Streaming tar reader with transparent handling of meta-entries (PAX headers, GNU long name/link), sparse decoding, and optional raw-byte accounting.
- **Important symbols/configuration:** `Reader.Next`, `readHeader`, `handleRegularFile`, `handleSparseFile`, `parsePAX`, `readGNUSparseMap{0x1,1x0}`, `RawAccounting`, `RawBytes`.
- **Dependencies:** Consumes `Header`/typeflags/errors from `common.go`, block/format primitives from `format.go`, and parsing utilities from `strconv.go`.
- **Integration role:** Main ingestion path that normalizes diverse tar variants into a single `Header` + file stream abstraction (`Read`/`writeTo`).
- **Risks:** Sparse parsing is complex and error-prone (multiple legacy GNU variants); persistent sticky error model means one failure invalidates future reads; `RawAccounting` introduces memory overhead and state-reset behavior users must understand.
- **Study notes:** Trace one `Next()` lifecycle: discard previous payload/pad, parse header, consume meta entries, merge PAX/GNU overlays, then expose final file entry.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime1.go`
- **Purpose:** OS-specific access/change time extraction for `linux dragonfly openbsd solaris`.
- **Important symbols/configuration:** Build tag selection; `statAtime`, `statCtime` using `st.Atim`/`st.Ctim`.
- **Dependencies:** Called by `stat_unix.go` during header population.
- **Integration role:** Keeps `statUnix` portable across Unix variants with differing `syscall.Stat_t` fields.
- **Risks:** Relies on syscall struct field compatibility for tagged platforms.
- **Study notes:** Paired with `stat_actime2.go`; only one file is compiled per target OS set.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime2.go`
- **Purpose:** OS-specific access/change time extraction for `darwin freebsd netbsd`.
- **Important symbols/configuration:** Build tag selection; `statAtime`, `statCtime` using `Atimespec`/`Ctimespec`.
- **Dependencies:** Called by `stat_unix.go`.
- **Integration role:** Alternate timestamp adapter for BSD-family syscall layout.
- **Risks:** Same portability sensitivity as `stat_actime1.go`.
- **Study notes:** Confirms package uses compile-time polymorphism, not runtime branching, for syscall field differences.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/stat_unix.go`
- **Purpose:** Unix metadata enricher for `FileInfoHeader`: UID/GID, user/group names, atime/ctime, device major/minor extraction.
- **Important symbols/configuration:** `init(){sysStat=statUnix}`, `userMap/groupMap` caches (`sync.Map`), GOOS-specific `Rdev` bit extraction logic.
- **Dependencies:** Uses `statAtime/statCtime` from tagged files and `Header` fields from `common.go`.
- **Integration role:** Plugs OS stat details into generic tar header generation path.
- **Risks:** Username/groupname cache can become stale after OS-side renames; Solaris device major/minor extraction is TODO; `os/user` lookups are best-effort and may silently not populate names.
- **Study notes:** Device number packing differs materially by OS; verify behavior if archives include char/block devices.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/strconv.go`
- **Purpose:** String/numeric/time/PAX parsing and formatting primitives used by header encoder/decoder.
- **Important symbols/configuration:** `parser`/`formatter`, `parseNumeric` (octal + GNU base-256), `fitsInOctal`, `fitsInBase256`, `parsePAXRecord`, `formatPAXRecord`, `parsePAXTime`, `formatPAXTime`, `validPAXRecord`.
- **Dependencies:** Used heavily by `reader.go`, `writer.go`, and `common.go`.
- **Integration role:** Central correctness boundary for field encoding constraints and tolerant decoding behavior.
- **Risks:** Liberal parsing is necessary for compatibility but can mask malformed producer behavior; overflow/error handling relies on sticky `parser.err`; PAX validation intentionally asymmetric (different key/value NUL rules).
- **Study notes:** Base-256 branch is critical for GNU large/negative numeric support; study `parsePAXRecord` length-prefix handling for robustness guarantees.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/vbatts/tar-split/archive/tar/writer.go`
- **Purpose:** Streaming tar writer that selects USTAR/PAX/GNU, emits headers/meta-files, writes payload with size enforcement, and finalizes with trailer blocks.
- **Important symbols/configuration:** `Writer.WriteHeader`, `Flush`, `Close`, `writeUSTARHeader`, `writePAXHeader`, `writeGNUHeader`, `templateV7Plus`, `writeRawFile`, `regFileWriter`.
- **Dependencies:** Relies on `Header.allowedFormats()` from `common.go`, block/format constants from `format.go`, and string/numeric/PAX formatters from `strconv.go`.
- **Integration role:** Main egress path converting normalized `Header` plus content stream into concrete tar bytes.
- **Risks:** Format auto-selection may surprise callers unless `Header.Format` is set; PAX/global header behavior can emit extra entries; sparse writer paths exist but are effectively disabled by TODO sections; sticky error state makes recovery impossible once faulted.
- **Study notes:** Key control point is `allowedFormats` result ordering (`USTAR` preferred, then `PAX`, then `GNU`); inspect how `TypeRegA` normalization and timestamp rounding affect reproducibility.

