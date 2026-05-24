# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/tmpfile-util.c

Source group: `group-004066-03f3bc5c3b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/time-util.c`
- **Purpose:** Core time helpers for reading clocks, mapping timestamps between clocks, converting `timespec/timeval` <-> integer units, formatting spans, timezone file verification, and clock capability checks.
- **Important symbols/config:** `map_clock_id()`, `now()/now_nsec()`, `map_clock_usec_raw()/map_clock_usec()`, `dual_timestamp_*`, `triple_timestamp_*`, `timespec_load/store`, `timeval_load`, `format_timespan()`, `verify_timezone()`, `clock_supported()`. Large feature blocks are disabled with `#if 0 /* NM_IGNORED */`.
- **Dependencies:** libc time/syscalls (`clock_gettime`, `open`, etc.) plus internal helpers like `fd_verify_regular`, `loop_read_exact`, `path/string/log` utilities.
- **Integration role:** Shared base utility used by higher-level code for clock-safe arithmetic and string formatting with systemd-style semantics (`USEC_INFINITY`, saturating behavior).
- **Risks:** `now()` uses `assert_se(clock_gettime()==0)` (hard-fail on unexpected errors); cross-clock mapping uses separate `now()` calls (small drift window); month/year spans are approximate constants; timezone validity depends on filesystem content under `/usr/share/zoneinfo`.
- **Study notes:** In this NM-shared fork, many parse/format/timezone-enumeration APIs are intentionally compiled out, so only the visible active subset is available.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/time-util.h`
- **Purpose:** Public contract for time types, constants, formatting/parsing APIs, and inline arithmetic helpers.
- **Important symbols/config:** `usec_t/nsec_t`, `USEC_INFINITY/NSEC_INFINITY`, unit constants, `dual_timestamp`/`triple_timestamp`, `TimestampStyle`, `USEC_TIMESTAMP_FORMATTABLE_MAX` (depends on `SIZEOF_TIME_T`), `usec_add/usec_sub_*`, `usleep_safe`.
- **Dependencies:** `macro.h` (assertions, attributes, helpers), libc `<time.h>` and integer headers.
- **Integration role:** Central include for systemd-style time semantics across this shared library.
- **Risks:** Header exposes APIs that are disabled in this fork’s C file blocks; callers must avoid relying on unavailable implementations.
- **Study notes:** Compound-literal formatter macros (`FORMAT_TIMESTAMP*`) rely on block lifetime; safe only for immediate use.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/tmpfile-util.c`
- **Purpose:** Secure temporary file/path creation helpers with predictable permissions and collision-resistant naming.
- **Important symbols/config:** `fopen_temporary_at()`, `fopen_temporary_child_at()`, `mkostemp_safe()`, `unlink_tempfilep()`, `tempfn_xxxxxx()`, `tempfn_random()`, `tempfn_random_child()`, internal `tempfn_build()`.
- **Dependencies:** `openat`, `mkostemp`, umask helpers (`BLOCK_WITH_UMASK`), path parsing/join/simplify, random suffix generation (`random_u64`).
- **Integration role:** Used by code paths that need safe temp artifacts near target paths or inside temp dirs.
- **Risks:** `take_fdopen_unlocked` assumes short-lived/single-threaded `FILE*` usage; filename truncation in `tempfn_build()` may surprise callers for long basenames.
- **Study notes:** Advanced O_TMPFILE/link/rename helpers exist but are disabled under `NM_IGNORED`.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/tmpfile-util.h`
- **Purpose:** API surface for temp-file creation/linking/naming utilities.
- **Important symbols/config:** `fopen_temporary*`, `mkostemp_safe`, `tempfn_*`, `open_tmpfile_linkable*`, `LinkTmpfileFlags`, `link_tmpfile*`, `mkdtemp_*`.
- **Dependencies:** `fcntl.h`, `stdio.h`, standard types.
- **Integration role:** Shared interface for atomic-write style workflows and temp path generation.
- **Risks:** Header includes functions whose implementations may be compiled out in this fork; linkage depends on build configuration.
- **Study notes:** Inline wrappers normalize `AT_FDCWD` usage.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/umask-util.h`
- **Purpose:** Scoped umask manipulation helpers with automatic restoration.
- **Important symbols/config:** `_cleanup_umask_`, `WITH_UMASK(mask)`, `BLOCK_WITH_UMASK(mask)`, `umaskp()`.
- **Dependencies:** cleanup macro machinery from `macro.h`, `umask(2)`, `S_IFMT`.
- **Integration role:** Safety primitive used by file-creation code to avoid leaking permissive umask state.
- **Risks:** Macro technique relies on assumption that only low 9 bits are effective for umask; enforced by `assert_cc((S_IFMT & 0777)==0)`.
- **Study notes:** `WITH_UMASK` is a loop-macro idiom; keep usage simple and scoped.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/user-util.c`
- **Purpose:** In this fork’s active code, only UID validation/parsing is compiled.
- **Important symbols/config:** `uid_is_valid()` rejects `0xFFFFFFFF` and legacy `0xFFFF`; `parse_uid()` uses strict `safe_atou32_full` flags (no sign, no leading zero, no leading whitespace) and returns `-ENXIO` for syntactically numeric-but-invalid UID values.
- **Dependencies:** parse helpers (`safe_atou32_full`), assertions/macros.
- **Integration role:** Provides strict numeric UID parsing for code paths that distinguish numeric IDs from names.
- **Risks:** Strict parsing may reject inputs some systems accept (`"0001"`), by design.
- **Study notes:** Most user/group/NSS logic in this file is present but disabled (`NM_IGNORED`).

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/user-util.h`
- **Purpose:** Full user/group utility API and constants contract.
- **Important symbols/config:** UID/GID ranges (`HOME_UID_*`, `MAP_UID_*`), `UserCredsFlags`, `ValidUserFlags`, `UID_NOBODY/GID_NOBODY`, password marker constants, pointer<->uid/gid macros.
- **Dependencies:** passwd/group/shadow headers and `string-util.h`.
- **Integration role:** Declares broader systemd-style account helpers for consumers in this shared subtree.
- **Risks:** API breadth exceeds currently active implementation in this fork; potential link-time mismatch if disabled functions are referenced.
- **Study notes:** `shell_is_placeholder()` and `userns_supported()` are lightweight inline checks often used as guards.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/utf8.c`
- **Purpose:** UTF-8 validation, conversion, and sanitization primitives.
- **Important symbols/config:** `unichar_is_valid()`, `utf8_encoded_to_unichar()`, `utf8_encoded_valid_unichar()`, `utf8_is_valid_n()`, `utf8_is_printable_newline()`, `utf8_escape_invalid()`, `ascii_is_valid_n()`, `utf8_to_ascii()`, `utf8_encode_unichar()`.
- **Dependencies:** internal alloc/string/macro helpers; unicode helpers (`gunicode.h` mostly for disabled paths).
- **Integration role:** Input hygiene layer for components that must reject malformed UTF-8/control chars (e.g., user metadata validation).
- **Risks:** Counted validators treat embedded NUL as invalid textual data; callers handling binary blobs must not reuse these APIs blindly.
- **Study notes:** Many UTF-16 and console-width helpers are compiled out in this fork.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/utf8.h`
- **Purpose:** Public UTF-8/UTF-16 utility declarations and constants.
- **Important symbols/config:** `UTF8_REPLACEMENT_CHARACTER`, `UTF8_BYTE_ORDER_MARK`, validation APIs (`utf8_is_valid_n`, `utf8_encoded_valid_unichar`), conversion APIs (`utf8_to_ascii`, `utf8_encode_unichar`, UTF-16 helpers), printable checks.
- **Dependencies:** standard char/size types and `macro.h`.
- **Integration role:** Shared contract used by parsing/validation code across the basic utility layer.
- **Risks:** Header declares functions that may be disabled in current C build via `NM_IGNORED`; usage must follow actual compiled subset.
- **Study notes:** `utf8_is_printable` is a macro alias that allows newlines by default.

