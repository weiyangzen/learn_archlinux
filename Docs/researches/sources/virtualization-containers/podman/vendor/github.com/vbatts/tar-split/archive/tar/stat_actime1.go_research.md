# Research: sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime1.go

Source group: `group-035514-05f510ee1634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/common.go`
- **Purpose:** Core type/error/constants layer for tar headers; validates header encodability across USTAR/PAX/GNU; provides `Header` API, sparse-map helpers, and `os.FileInfo` interop.
- **Important symbols/configuration:** `Header`, typeflag constants (`TypeReg`, `TypeXHeader`, `TypeGNUSparse`, etc.), PAX key constants, `basicKeys`, `allowedFormats()`, sparse helpers (`validateSparseEntries`, `alignSparseEntries`, `invertSparseEntries`), `FileInfoHeader`, `isHeaderOnlyType`.
- **Dependencies:** Uses format primitives from `format.go` (`Format`, `block`, `blockPadding`) and numeric/string helpers from `strconv.go` (`fitsInOctal`, `fitsInBase256`, `formatPAXTime`, `validPAXRecord`, etc.).
- **Integration role:** Central decision point before writing headers; normalizes metadata for reader/writer paths; bridges between filesystem metadata and tar metadata.
- **Risks:** Explicit UID/GID truncation risk on 32-bit; `TypeXGlobalHeader` strictly constrained; sparse write/read checks partly disabled via TODO blocks; format selection can fall back to errors with multiple interacting causes.
- **Study notes:** `allowedFormats()` is the most important flow to understand (field-by-field constraints + generated `paxHdrs` + preferred format logic).

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/format.go`
- **Purpose:** Defines tar format bitmask model and raw block/header layouts for V7/USTAR/PAX/GNU/STAR detection and encoding.
- **Important symbols/configuration:** `Format` enum and bit-ops (`has`, `mayBe`, `mayOnlyBe`, `mustNotBe`), magic constants, size constants (`blockSize=512`, `maxSpecialFileSize`), `block` methods (`GetFormat`, `SetFormat`, `ComputeChecksum`), header view types (`headerV7`, `headerGNU`, `headerUSTAR`, etc.).
- **Dependencies:** Used by both `reader.go` and `writer.go` for binary parsing/serialization; checksum and magic logic is the format gate.
- **Integration role:** Binary contract between high-level `Header` fields and on-disk tar bytes.
- **Risks:** Format is inferred heuristically after checksum; `FormatUSTAR|FormatPAX` overlap is intentional and can be subtle; panic path in `SetFormat` for invalid format bitsets.
- **Study notes:** Learn field offsets and `ComputeChecksum` behavior first; many higher-level behaviors depend on these low-level slices being exact.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/reader.go`
- **Purpose:** Streaming tar reader with support for meta-headers (PAX/GNU longname), sparse-file decoding, and optional raw-byte accounting.
- **Important symbols/configuration:** `Reader`, `Next()`, `readHeader()`, `handleRegularFile()`, `handleSparseFile()`, `parsePAX()`, `mergePAX()`, sparse map readers (`readOldGNUSparseMap`, `readGNUSparseMap1x0`, `readGNUSparseMap0x1`), `regFileReader`, `sparseFileReader`, `discard`.
- **Dependencies:** Uses constants/types/helpers from `common.go`, `format.go`, `strconv.go`; sparse validation/inversion via `validateSparseEntries`/`invertSparseEntries`.
- **Integration role:** Converts raw archive stream into normalized `Header` + content read interface while hiding tar-internal pseudo-files.
- **Risks:** Sticky error model means one bad read poisons reader; sparse handling has strict consistency checks (`errMissData`, `errUnrefData`); malformed EOF/zero-block sequences return `ErrHeader`; PAX UID/GID parse still casts to `int`.
- **Study notes:** `next()` loop is key: discard previous payload/pad, parse header, consume meta entries until a real file is returned.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime1.go`
- **Purpose:** OS-specific access/change time extraction for linux/dragonfly/openbsd/solaris builds.
- **Important symbols/configuration:** Build tag `// +build linux dragonfly openbsd solaris`; `statAtime`, `statCtime` using `Stat_t.Atim`/`Ctim`.
- **Dependencies:** Called by `stat_unix.go`.
- **Integration role:** Supplies platform-specific timestamp field mapping into `Header.AccessTime` and `Header.ChangeTime`.
- **Risks:** Relies on struct field names that vary by platform; correctness depends on build tags matching syscall ABI.
- **Study notes:** Pair with `stat_actime2.go` to see per-OS syscall differences.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime2.go`
- **Purpose:** OS-specific access/change time extraction for darwin/freebsd/netbsd builds.
- **Important symbols/configuration:** Build tag `// +build darwin freebsd netbsd`; uses `Atimespec`/`Ctimespec`.
- **Dependencies:** Called by `stat_unix.go`.
- **Integration role:** Same role as `stat_actime1.go`, different syscall struct layout.
- **Risks:** Same ABI/build-tag sensitivity.
- **Study notes:** Minimal shim; main behavior is selected at compile time.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/stat_unix.go`
- **Purpose:** Unix metadata enricher for `FileInfoHeader` via `sysStat` hook.
- **Important symbols/configuration:** `init(){ sysStat = statUnix }`, UID/GID/name cache maps (`sync.Map`), `statUnix` logic for owner/group lookup, atime/ctime propagation, device major/minor extraction per `runtime.GOOS`.
- **Dependencies:** Requires OS-specific `statAtime/statCtime`; invoked from `common.go` `FileInfoHeader`.
- **Integration role:** Adds Unix-specific fidelity (ownership, times, device nodes) when creating tar headers from filesystem entries.
- **Risks:** Username/groupname caches can become stale after OS renames; `os/user` lookups are best-effort and may silently fail; Solaris dev major/minor TODO not implemented.
- **Study notes:** Device-number bit extraction is copied from `x/sys/unix`; verify when auditing cross-platform correctness.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/strconv.go`
- **Purpose:** String/numeric/time/PAX record parsing and formatting primitives used by reader/writer.
- **Important symbols/configuration:** `parser`/`formatter`, `parseNumeric` (octal + GNU base-256), `formatNumeric`, `fitsInOctal`, `fitsInBase256`, PAX helpers (`parsePAXTime`, `formatPAXTime`, `parsePAXRecord`, `formatPAXRecord`, `validPAXRecord`), ASCII sanitizers (`isASCII`, `toASCII`).
- **Dependencies:** Used heavily by `common.go`, `reader.go`, `writer.go`.
- **Integration role:** Encodes/decodes tar header fields and PAX extensions consistently; central for compatibility with non-strict archives.
- **Risks:** Liberal parsing accepts some non-ideal data; integer overflow paths collapse to `ErrHeader`; ASCII conversion can drop bytes (`toASCII`) in PAX-writing flows.
- **Study notes:** Understand base-256 path and PAX record length math; these are common bug surfaces in tar libraries.

### `sources/virtualization-containers/podman/vendor/github.com/vbatts/tar-split/archive/tar/writer.go`
- **Purpose:** Streaming tar writer with automatic format selection, meta-header emission (PAX/GNU long name/link), padding/trailer management, and bounded write semantics.
- **Important symbols/configuration:** `Writer`, `WriteHeader`, `Flush`, `Close`, format-specific writers (`writeUSTARHeader`, `writePAXHeader`, `writeGNUHeader`), `templateV7Plus`, `writeRawFile`, `writeRawHeader`, `splitUSTARPath`, `regFileWriter`, `sparseFileWriter`.
- **Dependencies:** `Header.allowedFormats()` from `common.go`; block formatting from `format.go`; parsers/formatters from `strconv.go`.
- **Integration role:** Main outbound serialization path used to produce compliant archives while minimizing unnecessary PAX overhead.
- **Risks:** Sticky writer error state; header-only types force logical size zero regardless of `Header.Size`; sparse write support is largely TODO-disabled despite scaffolding; format fallback order may surprise callers expecting exact format unless `Header.Format` is set.
- **Study notes:** `WriteHeader` + `allowedFormats` + format-specific write path is the critical control flow; padding and trailer correctness (`Flush`/`Close`) are essential for archive validity.

