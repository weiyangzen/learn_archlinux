# Research: sources/base-system/file/src/apprentice.c

Source group: `group-002067-b0609062cbe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/file/src/.cvsignore`
- **Purpose:** Legacy VCS ignore list for build/generated artifacts (`Makefile`, `config.*`, `.libs`, `*.lo`, `magic.h`, test binaries).
- **Important config/symbols:** Pattern list mixes autotools outputs and local binaries (`file`, `test`), plus `.gitignore` itself.
- **Dependencies:** Tied to autotools/libtool build flow.
- **Integration role:** Developer hygiene file; no runtime effect.
- **Risks / study notes:** Coexists with modern Git ignores; stale entries can hide useful generated diagnostics.

### `sources/base-system/file/src/BNF`
- **Purpose:** Informal grammar spec for `magic(5)` rule language.
- **Important symbols/configuration:** `query/line/level`, offset forms (`absolute`, `&relative`, indirect `(...)`), type system (`numeric`, `string`, `regex`, `default`), test operators, message formatting.
- **Dependencies:** Mirrors parser behavior in `apprentice.c` (`parse`, modifiers, operators).
- **Integration role:** Human reference for authoring/validating magic database syntax.
- **Risks / study notes:** File explicitly says parser diverges slightly; treat as guidance, not canonical truth.

### `sources/base-system/file/src/Makefile.am`
- **Purpose:** Automake build definition for `libmagic.la` and `file` executable.
- **Important symbols/configuration:** `MAGIC=$(pkgdatadir)/magic`, `AM_CPPFLAGS` embeds default magic path; `libmagic_la_SOURCES`; optional `MINGWLIBS`; generated `magic.h` from `magic.h.in`.
- **Dependencies:** autotools/libtool, platform conditionals (`MINGW`), math library (`-lm`).
- **Integration role:** Central source inventory and link topology for library + CLI.
- **Risks / study notes:** Generated `magic.h` version substitution (`X.YY`) is build-critical; missing source updates here causes link drift.

### `sources/base-system/file/src/apprentice.c`
- **Purpose:** Core magic database loader/parser/compiler/sorter for libmagic.
- **Important symbols/configuration:** `type_tbl`/`special_tbl`, `parse()` state machine, `parse_*` annotations (`mime`, `ext`, `apple`, `strength`), map types (`USER/MALLOC/MMAP`), `check_buffer()` for `.mgc` ABI/version checks, strength scoring (`file_magic_strength`).
- **Dependencies:** `file.h`, `magic.h`, `swap.h`, regex helpers, filesystem APIs, optional `mmap`.
- **Integration role:** Bridge between textual magic rules and runtime matching structures (`mlist`, `magic_map`); also compiles/loads binary `.mgc`.
- **Risks / study notes:** Complex parser with many flags/modifiers is regression-prone; careful with overflow checks, continuation-level logic, byteswap correctness, and ownership rules in map/list cleanup.

### `sources/base-system/file/src/apptype.c`
- **Purpose:** OS/2 executable type detection hook.
- **Important symbols/configuration:** `file_os2_apptype`, `DosQueryAppType`, OS/2 type flags (`FAPPTYP_*`), temp-file fallback when input buffer lacks filename.
- **Dependencies:** Enabled under `__EMX__`; OS/2 APIs and path splitting.
- **Integration role:** Optional platform-specific classifier used in broader detection pipeline.
- **Risks / study notes:** Legacy path; temp-file flow and `.com` heuristics are brittle and likely low-test coverage on modern systems.

### `sources/base-system/file/src/ascmagic.c`
- **Purpose:** Text-content classifier/descriptor after encoding analysis.
- **Important symbols/configuration:** `file_ascmagic`, `file_ascmagic_with_encoding`, `trim_nuls`, UTF-8 conversion (`encode_utf8`), line terminator/long-line/escape-overstrike reporting.
- **Dependencies:** `encoding.c` (`file_encoding`), `softmagic` text checks, output helpers (`file_printf`, `file_replace`).
- **Integration role:** Produces “ASCII/Unicode text …” style descriptions and MIME `text/plain` behavior.
- **Risks / study notes:** Output composition depends on flags (`MAGIC_MIME`, `MAGIC_CONTINUE`, `MAGIC_APPLE`, `MAGIC_EXTENSION`); subtle formatting regressions are easy.

### `sources/base-system/file/src/asctime_r.c`
- **Purpose:** Compatibility shim when native `asctime_r` is missing.
- **Important symbols/configuration:** Wraps `asctime()` then `memcpy` 26 bytes.
- **Dependencies:** libc `asctime`.
- **Integration role:** Portability fallback used by time-formatting paths.
- **Risks / study notes:** Comment notes it is not truly thread-safe; inherits `asctime` static-buffer behavior.

### `sources/base-system/file/src/asprintf.c`
- **Purpose:** Compatibility wrapper implementing `asprintf` via `vasprintf`.
- **Important symbols/configuration:** Variadic forwarding only.
- **Dependencies:** libc `vasprintf`.
- **Integration role:** Uniform formatted-allocation API used across sources.
- **Risks / study notes:** Assumes `vasprintf` exists; portability depends on configure checks.

### `sources/base-system/file/src/buffer.c`
- **Purpose:** Buffer lifecycle and tail-fill helper for `struct buffer`.
- **Important symbols/configuration:** `buffer_init`, `buffer_fini`, `buffer_fill` (reads end-of-file window via `pread` for regular files).
- **Dependencies:** `fstat`, `pread`, `malloc`, `FILE_BADSIZE` conventions.
- **Integration role:** Shared I/O substrate used by detectors needing both head and tail context.
- **Risks / study notes:** `buffer_fill` mutates cached state in `const` parameter via cast; callers must respect one-time fill semantics.

### `sources/base-system/file/src/cdf.c`
- **Purpose:** Parser for Microsoft Compound/Composite Document File (legacy Office binary containers).
- **Important symbols/configuration:** endian helpers (`CDF_TOLE*`), sector/chain readers (`cdf_read_sat`, `cdf_read_ssat`, `cdf_read_*_sector_chain`), directory and property parsing (`cdf_read_dir`, `cdf_read_property_info`), safety limits (`CDF_LOOP_LIMIT`, bounds checks).
- **Dependencies:** `cdf.h` types/macros, file I/O (`pread`), optional byteswap headers.
- **Integration role:** Powers detection/metadata extraction for CDF-based formats.
- **Risks / study notes:** High parser complexity with adversarial-input exposure; bounds math and chain-loop protections are critical security surfaces.

### `sources/base-system/file/src/cdf.h`
- **Purpose:** Public/internal interface contract for CDF parsing.
- **Important symbols/configuration:** on-disk structs (`cdf_header_t`, `cdf_directory_t`), constants (`CDF_MAGIC`, sector IDs, variant/property types), function prototypes.
- **Dependencies:** platform time/socket compatibility shims for some targets.
- **Integration role:** Shared schema/API consumed by `cdf.c`, `cdf_time.c`, and callers.
- **Risks / study notes:** Struct layout and constants must stay aligned with CDF spec; API changes ripple widely.

### `sources/base-system/file/src/cdf.mk`
- **Purpose:** Standalone debug/test build recipe for CDF module.
- **Important symbols/configuration:** `-DTEST -DCDF_DEBUG`, links `cdf.o cdf_time.o`.
- **Dependencies:** make + compiler environment.
- **Integration role:** Developer utility for isolated CDF testing, not normal library build path.
- **Risks / study notes:** Divergent flags from production can hide/reveal behavior differences.

### `sources/base-system/file/src/cdf_time.c`
- **Purpose:** CDF timestamp conversion and safe printable time helpers.
- **Important symbols/configuration:** `cdf_timestamp_to_timespec`, `cdf_ctime`, leap/year/day helpers.
- **Dependencies:** `time.h`, `cdf.h`, optional platform `ctime_r`.
- **Integration role:** Converts FILETIME-like CDF values into user-facing date strings.
- **Risks / study notes:** Manual calendar math + `mktime` assumptions may differ across libc/timezone behavior; edge years guarded but still tricky.

### `sources/base-system/file/src/compress.c`
- **Purpose:** Compression detection and decompression pipeline for recursive type analysis.
- **Important symbols/configuration:** magic table `compr[]`, built-in decompressors (`zlib`, `bz2`, `xz/lzma`, `zstd`, `lzlib`), external tool fallback (`gzip`, `xz`, etc.), `file_zmagic`, `uncompressbuf`.
- **Dependencies:** optional compression libs, process APIs (`fork/vfork`, `spawn`, `pipe`, `waitpid`, `signal`), `file_buffer`.
- **Integration role:** Enables `-z/-Z` behavior and “compressed data containing …” descriptions.
- **Risks / study notes:** Concurrency/process FD inheritance and pipe deadlock handling are delicate; this file is a major robustness/security hotspot.

### `sources/base-system/file/src/ctime_r.c`
- **Purpose:** Compatibility shim for missing `ctime_r`.
- **Important symbols/configuration:** wraps `ctime()` + fixed-size copy.
- **Dependencies:** libc `ctime`.
- **Integration role:** Portability support.
- **Risks / study notes:** Same thread-safety caveat as `asctime_r.c`.

### `sources/base-system/file/src/der.c`
- **Purpose:** DER/ASN.1 parser support used by magic tests (`der` type).
- **Important symbols/configuration:** tag/length decoders (`gettag`, `getlength`), symbolic tag names, runtime match helpers (`der_offs`, `der_cmp`), optional `TEST_DER` standalone parser.
- **Dependencies:** `der.h`, `magic.h`, `file.h`.
- **Integration role:** Lets magic rules navigate/compare DER structures rather than raw bytes only.
- **Risks / study notes:** Length/tag parsing must remain strict against malformed encodings; notable typo in tag macro name (`DER_TAG_BIT STRING`) suggests maintenance hazard.

### `sources/base-system/file/src/der.h`
- **Purpose:** Declarations for DER helper functions.
- **Important symbols/configuration:** `der_offs`, `der_cmp` prototypes.
- **Dependencies:** relies on `struct magic_set`/`struct magic` types from core headers.
- **Integration role:** Minimal public seam between DER module and matcher.
- **Risks / study notes:** Small surface, but ABI mismatch would break DER magic support quickly.

### `sources/base-system/file/src/dprintf.c`
- **Purpose:** Local fallback implementation of `dprintf`.
- **Important symbols/configuration:** fixed 1KB stack buffer + `vsnprintf` + `write`.
- **Dependencies:** stdio/unistd varargs.
- **Integration role:** Portability helper for codepaths needing fd-based formatted output.
- **Risks / study notes:** Returns error on truncation; callers must tolerate failure for long messages.

### `sources/base-system/file/src/elfclass.h`
- **Purpose:** Shared ELF-class parsing code fragment (likely included by class-specific ELF readers).
- **Important symbols/configuration:** ELF type dispatch (`ET_CORE/EXEC/DYN/REL`), header count limits (`ms->elf_*_max`), calls into `dophn_core`, `dophn_exec`, `doshn`.
- **Dependencies:** surrounding compilation unit must provide symbols/macros (`elfhdr`, `clazz`, helper funcs).
- **Integration role:** Centralized logic for ELF section/program/note traversal limits and flow.
- **Risks / study notes:** It is a partial include fragment, not standalone C; easy to misread without parent context.

### `sources/base-system/file/src/encoding.c`
- **Purpose:** Character encoding detector feeding text-vs-binary decisions.
- **Important symbols/configuration:** `file_encoding`, UTF validators (`file_looks_utf8`, BOM/UTF-16/UTF-32 checks), ASCII/Latin/extended/EBCDIC heuristics, `text_chars` policy table.
- **Dependencies:** `magic.h`, memory allocation, helper conversions.
- **Integration role:** Supplies encoding labels and Unicode buffer for `ascmagic` and text softmagic.
- **Risks / study notes:** Heuristic boundary decisions (control chars, UTF validity, EBCDIC mapping) directly affect user-visible classification quality.

### `sources/base-system/file/src/file.c`
- **Purpose:** CLI front-end (`main`) for the `file` command.
- **Important symbols/configuration:** option parsing (`-z`, `-m`, `-e`, `-P`, MIME flags, `-C/-c/-l` actions), parameter table `pm[]`, exclude table `nv[]`, file iteration (`process`, `unwrap`), error/report helpers.
- **Dependencies:** libmagic API (`magic_open/load/file/...`), getopt, optional sandbox integrations (`seccomp`, `landlock`), locale/wide-char support.
- **Integration role:** User-facing orchestration layer over libmagic engine.
- **Risks / study notes:** Behavior matrix across many flags is complex; CLI compatibility and output formatting are sensitive to regressions.

