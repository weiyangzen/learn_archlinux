# Research: sources/base-system/file/src/localtime_r.c

Source group: `group-002068-3cca69cafb97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/file/src/file.h`
- **Purpose:** Core internal header for `file`/`libmagic`; defines shared types, constants, flags, limits, and function prototypes.
- **Important symbols/config:** `struct magic`, `struct magic_set`, `struct buffer`, `struct mlist`; `FILE_*` type IDs; string/regex flag bits; engine limits (`FILE_BYTES_MAX`, `FILE_REGEX_MAX`, etc.); visibility macros (`file_public`, `file_protected`).
- **Dependencies:** System headers (`stat`, `regex`, locale/time, fcntl), platform conditionals (`WIN32`, locale APIs), optional sandbox hooks (`seccomp`, `landlock`).
- **Integration role:** Contract layer binding parser/compiler/runtime modules (`apprentice`, `softmagic`, `readelf`, `readcdf`, text/JSON/CSV/SIMH detectors) under one state object.
- **Risks:** Large ABI surface; many compile-time branches; fixed-size fields (`MAXDESC`, `MAXstring`) can truncate data; subtle cross-platform format/endianness behavior.
- **Study notes:** Track how `magic_set.flags`, `event_flags`, and per-limit fields propagate into detection order and error paths.

## FILE: `sources/base-system/file/src/file_opts.h`
- **Purpose:** Declarative option table used to generate/drive CLI parsing and help text.
- **Important symbols/config:** `OPT`, `OPT_LONGONLY` entries; POSIXLY_CORRECT default markers; long-option ordering constraints.
- **Dependencies:** Consumed by option-processing code in `file.c`; relies on matching `OPTSTRING` and switch-case indices.
- **Integration role:** Single source of truth for user-facing switches (`--mime`, `--exclude`, `--parameter`, sandbox toggles, etc.).
- **Risks:** Ordering drift can break long-only option dispatch; docs and parser can diverge if table and switch logic are not updated together.
- **Study notes:** Verify generated/consumed enum values and long-option indexes in `file.c`.

## FILE: `sources/base-system/file/src/fmtcheck.c`
- **Purpose:** Local `fmtcheck` fallback: validates that a “replacement” format string is type-compatible with an expected one.
- **Important symbols/config:** `EFT` state enum; `get_next_format*` parser pipeline; Windows length-modifier handling (`I32`, `I64`).
- **Dependencies:** `ctype`, `string`, `file.h`; used where system `fmtcheck` is unavailable.
- **Integration role:** Protects formatting paths from mismatched `%` specifiers when magic descriptions are processed.
- **Risks:** Partial format-language model (not full C printf grammar); compatibility gaps can cause false reject/accept on edge cases.
- **Study notes:** Compare accepted conversion classes with `file_checkfmt()` in `funcs.c` for overlap/gaps.

## FILE: `sources/base-system/file/src/fsmagic.c`
- **Purpose:** Filesystem-level classifier (directory, symlink, device, fifo, socket, empty file) before content sniffing.
- **Important symbols/config:** `file_fsmagic()`, `handle_mime()`, symlink handling via `readlink` + `stat`; respects flags `MAGIC_SYMLINK`, `MAGIC_DEVICES`, `MAGIC_MIME`, `MAGIC_ERROR`.
- **Dependencies:** `stat/lstat/readlink`, platform device macros (`major/minor`), Windows `CreateFile`/`GetFileType`.
- **Integration role:** Fast prefilter in `magic.c:file_or_fd()`; can short-circuit full buffer analysis.
- **Risks:** Symlink resolution/path-length corner cases; platform-specific mode handling; error/silent/MIME branches are easy to regress.
- **Study notes:** Validate semantics for `-s`, `-L/-h`, and MIME+extension modes with broken links and special files.

## FILE: `sources/base-system/file/src/funcs.c`
- **Purpose:** Utility backbone: output buffering/formatting, error reporting, regex wrappers, printable conversion, GUID handling, misc helpers.
- **Important symbols/config:** `file_vprintf/file_printf`, `file_error*`, `file_buffer()` detection pipeline, `file_getbuffer()`, `file_regcomp/regexec` with C-locale forcing, `file_push_buffer/pop_buffer`.
- **Dependencies:** `magic.h`, `swap.h`, libc formatting/locale/regex/time; optional wide-char APIs.
- **Integration role:** Central runtime flow for content detection (tar/json/csv/simh/cdf/elf/softmagic/text), output accumulation, and diagnostics.
- **Risks:** Buffer growth limits (hard caps) can truncate/abort; locale switching may be thread-sensitive on non-`uselocale` systems; regex safety is heuristic.
- **Study notes:** Follow `file_buffer()` ordering and `MAGIC_NO_CHECK_*` flags; this defines behavioral precedence across detectors.

## FILE: `sources/base-system/file/src/getline.c`
- **Purpose:** Portable fallback implementation of `getdelim()`/`getline()`.
- **Important symbols/config:** Dynamic doubling reallocation; delimiter-terminated return semantics; guarded by `#if !HAVE_GETLINE`.
- **Dependencies:** stdio/stdlib/unistd/errno/string.
- **Integration role:** Compatibility layer for platforms lacking libc `getline`.
- **Risks:** Caller must manage buffer lifetime; EOF/error behavior mirrors common semantics but may differ subtly by platform.
- **Study notes:** Confirm build selects system vs fallback correctly in configure output.

## FILE: `sources/base-system/file/src/getopt_long.c`
- **Purpose:** Bundled BSD/GNU-like `getopt`/`getopt_long` replacement with permutation and long-option abbreviation logic.
- **Important symbols/config:** Global parser state (`optind`, `optarg`, `optopt`, `optreset`); `PERMUTE`, `IN_ORDER`, POSIXLY_CORRECT behavior; ambiguity handling.
- **Dependencies:** `mygetopt.h` or system `getopt.h`, env vars, `warnx`.
- **Integration role:** Ensures consistent option parsing where system implementation is missing/incompatible.
- **Risks:** Global mutable state is not thread-safe/reentrant; behavior differences vs GNU getopt can affect scripts.
- **Study notes:** Focus on `-W` long-option escape, permutation of non-options, and ambiguous long-option resolution.

## FILE: `sources/base-system/file/src/gmtime_r.c`
- **Purpose:** Fallback `gmtime_r` shim for systems lacking it.
- **Important symbols/config:** Calls `gmtime()`, copies result into caller `struct tm`.
- **Dependencies:** libc `gmtime`, `memcpy`.
- **Integration role:** Supports date formatting paths in `print.c`/other time printers.
- **Risks:** Returns `tmp` (source pointer) instead of `tm` (destination), which is nonstandard and can surprise callers.
- **Study notes:** Audit all call sites for reliance on return pointer identity.

## FILE: `sources/base-system/file/src/is_csv.c`
- **Purpose:** Lightweight CSV detector (RFC 4180-style structure check).
- **Important symbols/config:** `csv_parse()`, `eatquote()`, `CSV_LINES` cap, consistent field-count logic across lines.
- **Dependencies:** `magic.h` output/flag APIs; text-encoding result from earlier pipeline stage.
- **Integration role:** Built-in detector invoked before softmagic in `file_buffer()`.
- **Risks:** Heuristic parser (not full RFC coverage); can false-positive/false-negative on messy CSV variants.
- **Study notes:** Test quoted commas/newlines and non-CRLF inputs against `CSV_LINES` behavior.

## FILE: `sources/base-system/file/src/is_json.c`
- **Purpose:** Recursive JSON/NDJSON detector with basic structural validation.
- **Important symbols/config:** `json_parse*` family; token classes; recursion guard (`lvl > 500`); `JSON_COUNT` mode.
- **Dependencies:** `magic.h` for output flags; buffer from core pipeline.
- **Integration role:** Built-in detector before softmagic/text; emits `application/json` or `application/x-ndjson`.
- **Risks:** Hand-rolled parser may diverge from strict JSON edge cases; recursion/size heuristics may reject extreme valid data.
- **Study notes:** Validate number parsing and NDJSON branch (`jt == 2`) with real multi-line datasets.

## FILE: `sources/base-system/file/src/is_simh.c`
- **Purpose:** Detector for SIMH tape image format.
- **Important symbols/config:** `simh_parse()`, record-length parsing with endian handling, `SIMH_TAPEMARKS` cap, EOM/tapemark validation.
- **Dependencies:** `magic.h`, standard integer/string APIs.
- **Integration role:** Specialized built-in detector in pre-softmagic stage.
- **Risks:** Format heuristics rely on length-field sanity; malformed binary data can still mimic valid record sequences.
- **Study notes:** Review boundary checks around record skip and trailing length verification.

## FILE: `sources/base-system/file/src/is_tar.c`
- **Purpose:** Fast tar archive detector via header checksum and magic signatures.
- **Important symbols/config:** `is_tar()`, `from_oct()`, GNU/POSIX/old tar classification; GPKG exclusion fast-path.
- **Dependencies:** `tar.h` record layout, ctype/string.
- **Integration role:** Early built-in detector to avoid later misclassification as text-like content.
- **Risks:** Header-only check can misclassify crafted inputs; octal parsing is intentionally strict/simple.
- **Study notes:** Compare with magic-rule tar matching and ensure no conflict in report precedence.

## FILE: `sources/base-system/file/src/landlock.c`
- **Purpose:** Optional Linux Landlock sandbox setup (read-anywhere, constrained writes).
- **Important symbols/config:** `enable_landlock()`, ABI probing, ruleset creation, conditional tmpdir write permissions for pipe input.
- **Dependencies:** Linux Landlock syscalls/headers, `prctl`, `syscall`, file action constants from `file.h`.
- **Integration role:** Runtime hardening path parallel to seccomp when available.
- **Risks:** Kernel ABI/version variability; mode-dependent skip logic (compile/check/list) broadens permissions.
- **Study notes:** Cross-check with `seccomp.c` so combined policy still permits all required syscalls/file actions.

## FILE: `sources/base-system/file/src/localtime_r.c`
- **Purpose:** Fallback `localtime_r` shim for systems lacking it.
- **Important symbols/config:** Calls `localtime()`, copies into caller buffer.
- **Dependencies:** libc `localtime`, `memcpy`.
- **Integration role:** Used by datetime formatting when local-time mode is requested.
- **Risks:** Same return-pointer issue as `gmtime_r.c` (returns source pointer, not destination).
- **Study notes:** Verify caller expectations and whether standard-conforming return value matters in practice.

## FILE: `sources/base-system/file/src/magic.c`
- **Purpose:** Public libmagic API implementation (`magic_open/load/file/buffer/...`) plus core file/FD read orchestration.
- **Important symbols/config:** `magic_getpath`, `get_default_magic` (platform-specific search), `file_or_fd()`, parameter getters/setters, atime restore.
- **Dependencies:** `file.h`, `magic.h`, filesystem/utime APIs, optional Windows path logic, optional mmap paths.
- **Integration role:** Primary entry point bridging user API calls to internal detectors and output buffering.
- **Risks:** Complex OS-specific path/open/permission behavior; `file_or_fd` has many branches (stdin, pipes, unreadable files, preserve-atime).
- **Study notes:** Trace `file_or_fd()` lifecycle: `file_reset` -> `file_fsmagic` -> read strategy -> `file_buffer` -> `file_getbuffer`.

## FILE: `sources/base-system/file/src/magic.h.in`
- **Purpose:** Public libmagic API header template (processed during build).
- **Important symbols/config:** Flag bitmask definitions, `MAGIC_NO_CHECK_*`, API prototypes, parameter IDs, `MAGIC_VERSION` placeholder.
- **Dependencies:** Installed/consumed by external callers; generated from `.in`.
- **Integration role:** Stable interface contract for embedders and CLI frontend.
- **Risks:** Flag semantics must stay synchronized with runtime checks; placeholder substitution errors can break ABI/versioning.
- **Study notes:** Verify generated `magic.h` reflects current flags added in code (`JSON`, `SIMH`, etc.).

## FILE: `sources/base-system/file/src/memtest.c`
- **Purpose:** Allocation-tracing test tool via `malloc/free/calloc/realloc` interposition around libmagic usage.
- **Important symbols/config:** `dlsym(RTLD_NEXT, ...)` wrappers; `-b` mode tests `magic_buffer` via `mmap`; otherwise `magic_file`.
- **Dependencies:** `libdl`, `libmagic`, mmap/open/stat APIs.
- **Integration role:** Debug utility for memory behavior/leak triage, not core library logic.
- **Risks:** Interposer itself can perturb allocator behavior; simplistic logging/output may race in multithreaded runs.
- **Study notes:** Useful for reproducing allocation spikes in detection paths (`readelf`, `readcdf`, regex-heavy magic).

## FILE: `sources/base-system/file/src/mygetopt.h`
- **Purpose:** Local header for `getopt_long` compatibility when system headers are missing.
- **Important symbols/config:** `struct option`, `no_argument/required_argument/optional_argument`, prototype for `getopt_long`.
- **Dependencies:** `unistd.h`; paired with `getopt_long.c`.
- **Integration role:** Build portability shim for CLI parsing subsystem.
- **Risks:** Must stay API-compatible with callers expecting libc `getopt_long`.
- **Study notes:** Confirm macro/value parity with target platforms to avoid subtle parse differences.

## FILE: `sources/base-system/file/src/pread.c`
- **Purpose:** Fallback `pread` implementation for platforms without native `pread`.
- **Important symbols/config:** `lseek` to target offset, `read`, then restore original file position.
- **Dependencies:** `fcntl`, `unistd`.
- **Integration role:** Enables random-access parsers (`readelf`, `readcdf`) on minimal systems.
- **Risks:** Not atomic/thread-safe on shared descriptors; concurrent reads can race file position restoration.
- **Study notes:** Prefer native `pread` when available for correctness under concurrency.

## FILE: `sources/base-system/file/src/print.c`
- **Purpose:** Debug/warning/output-format helpers including magic rule dump and date/number formatting.
- **Important symbols/config:** `file_mdump`, `file_magwarn*`, `file_fmtdatetime/file_fmtdate/file_fmttime/file_fmtnum/file_fmtvarint`.
- **Dependencies:** `cdf.h` for Windows timestamp conversion; time/string/stdio.
- **Integration role:** Human-readable diagnostics for parser/check modes and runtime warnings.
- **Risks:** Formatting paths touch many type-specific branches; invalid time/date handling relies on defensive guards (`MAX_CTIME`, month clamp).
- **Study notes:** `file_mdump()` is key for understanding compiled magic semantics during troubleshooting.

## FILE: `sources/base-system/file/src/readcdf.c`
- **Purpose:** Parser/inference layer for CDF/OLE2 compound documents (MS Office, installer, thumbs.db, HWP, etc.).
- **Important symbols/config:** MIME/description lookup tables (`app2mime`, `name2mime`, `clsid2mime`), summary/property extraction, directory signature matching.
- **Dependencies:** `cdf.*` reader APIs, locale-sensitive string matching, `magic.h` output flags.
- **Integration role:** Built-in detector in `file_buffer()` for rich OLE-based type identification.
- **Risks:** Complex multi-stage parsing with many fallbacks; locale handling and string extraction heuristics can affect MIME mapping quality.
- **Study notes:** Follow `file_trycdf()` cleanup/error labels; this file is a major source of nuanced format identification.

## FILE: `sources/base-system/file/src/readelf.c`
- **Purpose:** Built-in ELF analyzer for executable/core metadata beyond simple magic rules.
- **Important symbols/config:** Endianness getters, program/section/note walkers (`dophn_exec`, `doshn`, `donote`), OS/build-id/PaX/AUXV/core-note interpretation.
- **Dependencies:** `readelf.h` structs/constants, `magic.h`, fd random-access (`pread`), optional `BUILTIN_ELF` and `ELFCORE`.
- **Integration role:** Augments output with linkage, interpreter, stripped/debug-info, BuildID, OS tags, core provenance.
- **Risks:** Very branch-heavy parser over untrusted binaries; bounds/offset checks are critical; many OS-specific note heuristics can drift.
- **Study notes:** Audit limit enforcement (`elf_*_max`, note counters, size checks) and `donote()` handling for robustness.

## FILE: `sources/base-system/file/src/readelf.h`
- **Purpose:** Portable ELF type/constant definitions used when host headers are unavailable/inadequate.
- **Important symbols/config:** 32/64-bit ELF headers, program/section/note/dynamic/capability structs; note type constants (GNU, NetBSD, Android, etc.).
- **Dependencies:** `stdint`; consumed by `readelf.c`.
- **Integration role:** Decouples ELF parsing logic from platform libc/kernel header availability.
- **Risks:** Constant/struct mismatch with modern toolchains or architectures can misparse binaries.
- **Study notes:** Keep synchronized with real ELF ABI additions used by modern notes/tags.

## FILE: `sources/base-system/file/src/seccomp.c`
- **Purpose:** Optional libseccomp sandbox policy for syscall restriction during analysis.
- **Important symbols/config:** `enable_sandbox()`, allow/deny/errno rule macros, dynamic write-permission decision (`needs_write`), ioctl allowlist.
- **Dependencies:** `libseccomp`, `prctl`, syscall/ioctl constants, `magic` action/flags.
- **Integration role:** Runtime hardening layer (complements Landlock) tailored for normal detect vs compile/check/list modes.
- **Risks:** Syscall allowlist can break on libc/kernel evolution; too strict rules may regress real workloads, too loose rules reduce security.
- **Study notes:** Revalidate rule set when adding new features (decompressors, tempfiles, new libc syscalls).

