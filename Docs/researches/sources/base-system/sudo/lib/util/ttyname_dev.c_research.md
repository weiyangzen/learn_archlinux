# Research: sources/base-system/sudo/lib/util/ttyname_dev.c

Source group: `group-008276-4530200e2883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/strsignal.c`
- **Purpose:** Compatibility wrapper `sudo_strsignal(int)` used when libc lacks `strsignal()`.
- **Important symbols/config:** `#ifndef HAVE_STRSIGNAL`; `sudo_sys_siglist` maps to `sys_siglist`, `_sys_siglist`, or external fallback; returns localized `"Unknown signal"` via `_()`.
- **Dependencies:** `<signal.h>`, `NSIG`, gettext macro `_`.
- **Integration role:** Central signal-to-text conversion for portable builds.
- **Risks:** Depends on platform `NSIG`/siglist consistency; unknown signals lose numeric detail (`XXX` note).
- **Study notes:** Check where fallback `sudo_sys_siglist` is populated (related generated headers in this group).

### `sources/base-system/sudo/lib/util/strsplit.c`
- **Purpose:** `sudo_strsplit_v1()` tokenizes non-destructively between `str` and `endstr` (works without NUL termination).
- **Important symbols/config:** `last` continuation pointer; separators are any chars in `sep`.
- **Dependencies:** debug macros (`debug_decl`, `debug_return_const_ptr`), used as safer `strtok_r` alternative.
- **Integration role:** Core parser primitive for config parsing (`sudo_conf.c` uses it heavily).
- **Risks:** Caller must pass valid bounds and maintain `last`; returned token is not NUL-terminated (length via pointer math).
- **Study notes:** Good fit for parsing slices from mutable/untrusted buffers without rewriting input.

### `sources/base-system/sudo/lib/util/strtobool.c`
- **Purpose:** Parse textual booleans into `1/0/-1`.
- **Important symbols/config:** `sudo_strtobool_v1`; accepts `0/1`, `yes/no`, `true/false`, `on/off` (case-insensitive).
- **Dependencies:** `strcasecmp`, sudo debug logging on invalid input.
- **Integration role:** Used by config setters (`disable_coredump`, `probe_interfaces`).
- **Risks:** No NULL guard; invalid values only reported via `-1` + debug log.
- **Study notes:** Fast first-char dispatch minimizes string compares.

### `sources/base-system/sudo/lib/util/strtoid.c`
- **Purpose:** Parse uid/gid-like IDs with separator validation and reserved-value rejection.
- **Important symbols/config:** `sudo_strtoidx_v1`, `sudo_strtoid_v1` (compat), `sudo_strtoid_v2` (simple API); `valid_separator()`; rejects `-1`/`UINT_MAX`.
- **Dependencies:** `sudo_strtonumx`, `id_t`, gettext `N_()`, errno.
- **Integration role:** Shared safe numeric parser for identity fields in policy/config paths.
- **Risks:** Returns `0` on error (ambiguous unless `errstrp` checked); separator validation is strict.
- **Study notes:** Design protects against legacy sentinel `-1` meaning “no change”.

### `sources/base-system/sudo/lib/util/strtomode.c`
- **Purpose:** Parse octal permission modes.
- **Important symbols/config:** `sudo_strtomode_v2` returns `mode_t`; range `[0, ACCESSPERMS]` (typically `0777`); `v1` returns int compat.
- **Dependencies:** `strtol(..., base 8)`, errno + localized error strings.
- **Integration role:** Validates mode text from user/config sources before filesystem use.
- **Risks:** Rejects symbolic modes by design; `0` also used as error return (must inspect `errstr`).
- **Study notes:** Explicit end-pointer/full-string check prevents partial-parse bugs.

### `sources/base-system/sudo/lib/util/strtonum.c`
- **Purpose:** Portable, strict bounded integer parser with overflow/underflow protection.
- **Important symbols/config:** `sudo_strtonumx` (returns end pointer) and `sudo_strtonum` (requires full-string parse); internal error states `STN_*`.
- **Dependencies:** `ctype`, errno, gettext `N_`.
- **Integration role:** Base numeric validator reused by higher-level parsers (`strtoid`, `ttysize`, etc.).
- **Risks:** Caller must handle `0` as possible error sentinel; whitespace/sign handling is permissive by design.
- **Study notes:** Pre-multiply boundary math avoids UB/overflow during accumulation.

### `sources/base-system/sudo/lib/util/sudo_conf.c`
- **Purpose:** Parse and store `sudo.conf` runtime settings (paths, debug specs, plugins, variables).
- **Important symbols/config:**
  - Dispatch tables: `sudo_conf_table[]` (`Debug`, `Path`, `Plugin`, `Set`) and `sudo_conf_var_table[]`.
  - `sudo_conf_data` holds settings, debug list, plugin list, path table.
  - `sudo_conf_read_v1(path, conf_types)` filters by bitmask (`(1 << table_index)`).
  - Defaults via `SUDO_CONF_*_INITIALIZER`; macOS-specific `GROUP_SOURCE_DEFAULT`.
- **Dependencies:** `sudo_strsplit`, `sudo_strtobool`, `sudo_strtonum`, secure-file helpers (`sudo_open_conf_path`, `sudo_secure_fd`), TAILQ containers, locale APIs.
- **Integration role:** Central config source for other util subsystems (`sudo_debug`, plugin loading paths, tty search path, behavior toggles).
- **Risks:**
  - Parser returns tri-state (`true/false/-1`) and callers must preserve semantics.
  - Memory ownership is manual (`dynamic` path tracking, list teardown in `sudo_conf_init`).
  - Locale switching to `"C"` is process-global (restored afterward).
- **Study notes:** `settings.updated` gates selective reset; repeated reads can reinitialize only requested config classes.

### `sources/base-system/sudo/lib/util/sudo_debug.c`
- **Purpose:** Full debug framework: registration, per-program instances, per-file outputs, level/subsystem filtering, formatted writes.
- **Important symbols/config:**
  - Priority/subsystem tables must match `sudo_debug.h`.
  - Core structs: `sudo_debug_instance`, `sudo_debug_output`.
  - APIs: `sudo_debug_register_v2`, `deregister`, `needed`, `vprintf2`, `execve2`, fd tracking/update helpers.
  - Fuzzing build switches to no-op stubs (`FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`).
- **Dependencies:** `sudo_conf` debug file specs, SLIST/TAILQ, `open/fcntl/writev`, `va_list`, time formatting.
- **Integration role:** Shared logging substrate across sudo core/plugins with runtime-configurable verbosity.
- **Risks:**
  - Global mutable state (`active_instance`, instance array) is not obviously synchronized.
  - Fixed max instances (`10`).
  - File open/ownership behavior may differ across environments (attempts `fchown(..., gid 0)`).
- **Study notes:** `sudo_debug_write2_v1` assembles one `writev` record (timestamp/program/pid/message/context), minimizing interleaving.

### `sources/base-system/sudo/lib/util/sudo_dso.c`
- **Purpose:** Portable dynamic shared object abstraction (`load/unload/findsym/strerror`) with static-preload fallback.
- **Important symbols/config:**
  - `preload_table` short-circuits runtime loading for statically linked symbols.
  - Platform branches: `HAVE_SHL_LOAD` (HP-UX), `HAVE_DLOPEN` (POSIX), or static-only fallback.
  - Linux multi-arch fallback `dlopen_multi_arch()`; AIX `RTLD_MEMBER` handling.
- **Dependencies:** `dlopen/dlsym/dlclose` or `shl_*`, path helpers (`sudo_stat_multiarch`, `sudo_basename`), errno.
- **Integration role:** Supports runtime plugin/module loading behind a stable sudo API.
- **Risks:** Complex platform-specific fallback paths; special-handle support (`NEXT/DEFAULT/SELF`) varies by libc.
- **Study notes:** Good example of “compat layer + preloaded symbol table” pattern for hardened portability.

### `sources/base-system/sudo/lib/util/sys_siglist.h`
- **Purpose:** Fallback signal-description table population (`sudo_sys_siglist[NSIG]`).
- **Important symbols/config:** Per-signal `#ifdef` guarded assignments to human-readable strings.
- **Dependencies:** `signal.h`, `NSIG`.
- **Integration role:** Feeds fallback signal text path used by `sudo_strsignal` on platforms lacking native support.
- **Risks:** This file is a code fragment style header (contains executable `if` statements at top level), so misuse outside intended inclusion context would fail.
- **Study notes:** Includes many non-portable signals conditionally, improving cross-OS coverage.

### `sources/base-system/sudo/lib/util/sys_signame.h`
- **Purpose:** Fallback short signal-name table (`HUP`, `INT`, etc.) for `sudo_sys_signame[NSIG]`.
- **Important symbols/config:** Mirrors `sys_siglist.h` pattern but with abbreviated names.
- **Dependencies:** `signal.h`, `NSIG`.
- **Integration role:** Companion mapping for signal formatting paths that prefer symbolic names.
- **Risks:** Same header-fragment caveat; conditional signal presence means table sparsity by platform.
- **Study notes:** Keeps compatibility behavior deterministic when libc lacks a native signame table.

### `sources/base-system/sudo/lib/util/term.c`
- **Purpose:** Terminal mode management utilities (echo off, raw/cbreak, restore, copy, tty checks).
- **Important symbols/config:**
  - State: `orig_term`, `cur_term`, `changed`.
  - Public globals for line-edit chars: `sudo_term_eof`, `sudo_term_erase`, `sudo_term_kill`.
  - `tcsetattr_nobg()` handles `SIGTTOU` race safely.
  - CVE mitigation: avoid tty ioctls on non-`S_ISCHR` fds.
- **Dependencies:** `termios`, `ioctl`, `sudo_lock_file`, debug macros.
- **Integration role:** Used by password prompting, pty/session handling, and terminal state hygiene around command execution.
- **Risks:** Global terminal state implies process-level assumptions; concurrent callers could interfere.
- **Study notes:** Restore logic intentionally refuses to overwrite terminal if external changes are detected.

### `sources/base-system/sudo/lib/util/timegm.c`
- **Purpose:** Provide `sudo_timegm()` when system lacks `timegm()`.
- **Important symbols/config:** `#ifndef HAVE_TIMEGM`; `get_gmtoff()` has `tm_gmtoff` and computed fallback variants; DST adjustment.
- **Dependencies:** `mktime`, `localtime_r`, `gmtime_r`.
- **Integration role:** UTC timestamp conversion for portability in time-sensitive features.
- **Risks:** DST/locale/timezone edge cases can be subtle; relies on `mktime` behavior.
- **Study notes:** Algorithm explicitly compensates day/year rollover between local and GMT.

### `sources/base-system/sudo/lib/util/ttyname_dev.c`
- **Purpose:** Resolve tty path by device number (`dev_t`) instead of fd.
- **Important symbols/config:**
  - Multiple implementations: `devname()`, `_ttyname_dev()`, or generic scanner.
  - Generic path uses `sudo_conf_devsearch_path()` and special-cases `/dev/pts/<minor>`.
  - Ignores known pseudo nodes (`/dev/stdin`, `/dev/stdout`, `/dev/stderr`).
- **Dependencies:** `stat/fstat/readlink/readdir`, `major/minor`, `sudo_strsplit`, sudo config path getter.
- **Integration role:** Needed when only device ID is available (logging/session attribution).
- **Risks:** Directory scanning cost and TOCTOU exposure; world-writable directories are skipped as a safety control.
- **Study notes:** Linux fast-path via `/proc/self/fd/{0,1,2}` avoids broad scans when possible.

### `sources/base-system/sudo/lib/util/ttysize.c`
- **Purpose:** Obtain terminal rows/cols with fallback behavior.
- **Important symbols/config:** `sudo_get_ttysize_v2(fd, rowp, colp)`; ioctl first, then `LINES`/`COLUMNS`, else defaults `24x80`.
- **Dependencies:** `TIOCGWINSZ`, `sudo_isatty`, `sudo_strtonum`.
- **Integration role:** Used by UI/output formatting where terminal dimensions matter.
- **Risks:** Environment fallback is user-controlled; parsing guards reduce abuse.
- **Study notes:** `sudo_isatty` wrapper includes non-char-device mitigation from `term.c`.

### `sources/base-system/sudo/lib/util/unlinkat.c`
- **Purpose:** Emulate `unlinkat()` when missing.
- **Important symbols/config:** `#ifndef HAVE_UNLINKAT`; handles `AT_FDCWD` directly; otherwise `open(".")` + `fchdir(dfd)` + `unlink(path)` + restore cwd.
- **Dependencies:** `open`, `fchdir`, `unlink`, `O_DIRECTORY`.
- **Integration role:** Keeps codebase using `unlinkat`-style API uniformly across old platforms.
- **Risks:** Process-global cwd change is inherently race-prone in multi-threaded contexts.
- **Study notes:** Comment notes deliberate avoidance of `O_PATH` for older Linux compatibility.

### `sources/base-system/sudo/lib/util/util.exp.in`
- **Purpose:** Export symbol list template for the util shared library ABI.
- **Important symbols/config:** Enumerates versioned public entry points (`*_v1`, `*_v2`) and globals (`sudo_term_*` chars).
- **Dependencies:** Build-time substitution (`@COMPAT_EXP@`) and linker export mechanics.
- **Integration role:** Defines externally visible API surface consumed by other sudo components/plugins.
- **Risks:** ABI stability pressure; removing/renaming entries can break binary compatibility.
- **Study notes:** Useful index to discover “public contract” vs internal helpers.

### `sources/base-system/sudo/lib/util/utimens.c`
- **Purpose:** Compatibility shims for `futimens`/`utimensat` using older APIs.
- **Important symbols/config:**
  - Built only if native APIs missing.
  - `utimens_ts_to_tv()` maps `timespec` to `timeval`, handling `UTIME_NOW`/`UTIME_OMIT`.
  - Emulation paths: `futimes`, `futime`, `utimes`, or `utime`.
- **Dependencies:** `stat/fstat/gettimeofday`, filesystem timestamp fields (`st_atim` variants), errno.
- **Integration role:** Preserves timestamp-update behavior across legacy Unix variants.
- **Risks:** Emulated paths lose nanosecond precision; `utimensat` emulation supports only `AT_FDCWD` and `flag==0` (`ENOTSUP` otherwise).
- **Study notes:** Extensive preprocessor mapping handles many struct stat timestamp layouts.

### `sources/base-system/sudo/lib/util/uuid.c`
- **Purpose:** UUID v4 generation and string conversion/parsing.
- **Important symbols/config:**
  - `sudo_uuid_create_v1` uses `arc4random_buf`, sets RFC 4122 version/variant bits.
  - `sudo_uuid_to_string_v1` emits canonical 36-char lowercase form.
  - `sudo_uuid_from_string_v1` validates hyphen positions and hex pairs.
- **Dependencies:** `sudo_rand`/`arc4random_buf`, `sudo_hexchar`, byte-order helpers.
- **Integration role:** Provides stable UUID utility API without external libuuid dependency.
- **Risks:** Parsing enforces exact canonical format (rejects alternate forms/uppercase with braces).
- **Study notes:** Network-byte-order normalization is applied before copying raw bytes out.

