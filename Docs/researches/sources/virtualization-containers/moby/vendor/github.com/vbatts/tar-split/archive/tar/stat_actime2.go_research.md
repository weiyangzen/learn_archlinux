# Research: sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime2.go

Source group: `group-034052-9891f748a06e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/common.go`
- **Purpose:** Core tar model/validation layer: `Header`, typeflag/PAX constants, shared errors, sparse-map utilities, `FileInfo` interop, and format eligibility (`Header.allowedFormats`).
- **Important symbols/config:** `Header`, `allowedFormats`, `Type*` constants, PAX keys (`paxPath`, `paxGNUSparse*`), `basicKeys`, sparse helpers (`validateSparseEntries`, `invertSparseEntries`, `alignSparseEntries`), `sysStat` hook.
- **Dependencies:** `Format` bitmask logic from `format.go`, numeric/string checks from `strconv.go`, OS metadata via `sysStat` (`stat_unix.go` on Unix).
- **Integration role:** Called by writer format selection and header emission; reader-populated headers flow through `FileInfo()`/`FileInfoHeader()` round-trips.
- **Risks:** Explicit UID/GID overflow warning on 32-bit; strict header validation can reject non-compliant archives; sparse support paths are partly disabled (TODO blocks), so sparse-related behavior is fragmented.
- **Study notes:** Trace precedence rules carefully: `Xattrs` overrides conflicting `PAXRecords`; derived PAX fields from `Header` override user-provided values.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/format.go`
- **Purpose:** Tar format taxonomy and raw block layout logic (V7/USTAR/PAX/GNU/STAR), plus checksum and format detection/encoding.
- **Important symbols/config:** `Format` bit flags and mask helpers, `block`/`header*` structs with fixed byte offsets, `GetFormat`, `SetFormat`, `ComputeChecksum`, constants (`blockSize=512`, `maxSpecialFileSize`, `maxSparseFileEntries`).
- **Dependencies:** Uses parser in `strconv.go` for checksum field parsing; used by reader/writer for block interpretation.
- **Integration role:** Canonical low-level boundary between byte stream and header semantics.
- **Risks:** `SetFormat` panics on invalid mask; format detection relies on checksum+magic only (follow-up validation happens elsewhere).
- **Study notes:** Byte-slice accessors define wire layout; understanding these offsets is key for debugging malformed tar headers.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/reader.go`
- **Purpose:** Streaming tar decoder with transparent handling of PAX/GNU meta-entries, sparse decoding, and optional raw-byte accounting for reassembly workflows.
- **Important symbols/config:** `Reader`, `Next`, `readHeader`, `handleRegularFile`, `handleSparseFile`, `parsePAX`, GNU sparse readers (`readOldGNUSparseMap`, `readGNUSparseMap1x0/0x1`), `RawAccounting`/`RawBytes`.
- **Dependencies:** `block` format detection (`format.go`), parsing/validation helpers (`strconv.go`, `common.go`), sparse entry rules from `common.go`.
- **Integration role:** Primary ingestion path for archive contents; hands normalized `Header` + data stream to callers.
- **Risks:** Sticky `tr.err` makes failures terminal for the reader instance; sparse parsing is complex and version-dependent; raw accounting can add memory/perf overhead.
- **Study notes:** `Next()` loops through meta headers until a real entry; this is critical to understand when debugging missing/renamed entries.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime1.go`
- **Purpose:** OS-specific access/change time extraction for `linux/dragonfly/openbsd/solaris`.
- **Important symbols/config:** Build tags; `statAtime`, `statCtime` using `st.Atim`/`st.Ctim`.
- **Dependencies:** `syscall.Stat_t`, `time.Unix`.
- **Integration role:** Plugged via `stat_unix.go` into `sysStat` path for `FileInfoHeader`.
- **Risks:** Platform field-name dependence; correctness tied to Go syscall struct definitions.
- **Study notes:** Pure adaptation layer; no policy logic here.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/stat_actime2.go`
- **Purpose:** OS-specific access/change time extraction for `darwin/freebsd/netbsd`.
- **Important symbols/config:** Build tags; `statAtime`, `statCtime` using `Atimespec`/`Ctimespec`.
- **Dependencies:** `syscall.Stat_t`, `time.Unix`.
- **Integration role:** Alternate compile-time backend for `stat_unix.go`.
- **Risks:** Same platform-struct coupling as `stat_actime1.go`.
- **Study notes:** Confirms per-OS syscall ABI differences are isolated cleanly.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/stat_unix.go`
- **Purpose:** Unix metadata enricher for headers (`Uid/Gid/Uname/Gname`, atime/ctime, device major/minor).
- **Important symbols/config:** `init(){ sysStat = statUnix }`, `userMap`/`groupMap` caches, per-OS `Rdev` decoding switch.
- **Dependencies:** `os/user` lookups, `syscall.Stat_t`, per-OS time helpers in `stat_actime*.go`.
- **Integration role:** Invoked by `FileInfoHeader` to populate richer tar header fields from filesystem stats.
- **Risks:** Username/group cache can become stale after OS renames; user/group lookup failures are silently tolerated; Solaris dev major/minor decoding is TODO.
- **Study notes:** Device decoding logic is copied from `x/sys/unix`, useful anchor when validating special device archives.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/strconv.go`
- **Purpose:** String/numeric/timestamp/PAX record encode-decode utilities used by both reader and writer.
- **Important symbols/config:** `parser`/`formatter`, `parseNumeric` (octal + GNU base-256), `formatNumeric`, `parsePAXTime`/`formatPAXTime`, `parsePAXRecord`/`formatPAXRecord`, `validPAXRecord`, `toASCII`.
- **Dependencies:** Standard `strconv`, `bytes`, `strings`, `time`; constants from `common.go` for PAX key semantics.
- **Integration role:** Central correctness layer for tar header field serialization and PAX metadata parsing.
- **Risks:** `toASCII` is lossy by design; base-256 overflow/error behavior is subtle; permissive UTF-8 stance is compatibility-driven and may keep malformed-but-common data.
- **Study notes:** Review negative-time correction logic in `formatPAXTime`/`parsePAXTime`; it’s easy to misread and important for reproducibility tests.

### `sources/virtualization-containers/moby/vendor/github.com/vbatts/tar-split/archive/tar/writer.go`
- **Purpose:** Streaming tar encoder that selects USTAR/PAX/GNU per header capability and writes payload with correct padding/trailer.
- **Important symbols/config:** `Writer`, `WriteHeader`, `Flush`, `Close`, format-specific paths (`writeUSTARHeader`, `writePAXHeader`, `writeGNUHeader`), low-level emitters (`templateV7Plus`, `writeRawHeader`, `writeRawFile`), path splitter `splitUSTARPath`.
- **Dependencies:** `Header.allowedFormats` (`common.go`), block formatting (`format.go`), parsing/format helpers (`strconv.go`).
- **Integration role:** Main archive production path; emits compatibility metadata (PAX records, GNU long name/link pseudo-files) automatically.
- **Risks:** Sparse write support is mostly TODO-disabled; shallow copy of header means internal map references are reused (safe for write path but worth awareness); strict size accounting returns `ErrWriteTooLong`.
- **Study notes:** Selection order is USTAR -> PAX -> GNU after `allowedFormats`; defaults intentionally round `ModTime` and clear atime/ctime unless format explicitly requested.

