# Research: sources/base-system/sudo/lib/util/mkdir_parents.c

Source group: `group-008275-34ca51a8e402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/lib/util/getentropy.c`
- **Purpose:** Portable `sudo_getentropy()` implementation when OS `getentropy(2)` is missing.
- **Key symbols/config:** `HAVE_GETENTROPY`, `HAVE_OPENSSL`, `SYS_getrandom`, `HAVE_SYSCTL`; fallback chain is `getrandom` → `RAND_bytes` → `sysctl` → `/dev/urandom` → hash-based fallback.
- **Dependencies/integration:** Uses `sudo_digest` (SHA-512), `sudo_rand` (`arc4random_buf`), many kernel/userland probes (`clock_gettime`, `gettimeofday`, `getrusage`, auxv, phdr).
- **Risks/study notes:** Fallback entropy quality is heuristic and platform-sensitive; `len > 256` hard-fails with `EIO`; `devfscheck` arg is unused; `fstat(0)` branch appears suspicious (`if (e == -1)` then inspects `st`), worth targeted review.

## `sources/base-system/sudo/lib/util/getgrouplist.c`
- **Purpose:** Unified `sudo_getgrouplist2_v1` across multiple platform APIs.
- **Key symbols/config:** Branches on `HAVE_GETGROUPLIST`, `HAVE_GETGROUPLIST_2`, `HAVE_GETGRSET` (AIX), `HAVE_NSS_SEARCH`, fallback `getgrent`.
- **Dependencies/integration:** Group resolution backend for identity/privilege setup; uses `reallocarray`, NSS internals (`nss_search`, `nss_groupsbymem`) when available.
- **Risks/study notes:** Complex per-OS behavior and semantics; dynamic/static buffer paths differ; NSS path has special handling for nscd fast/slow behavior and can report truncated results (`-1` with required size semantics).

## `sources/base-system/sudo/lib/util/gethostname.c`
- **Purpose:** Return malloc’d hostname and cached host-name max.
- **Key symbols/config:** `sudo_gethostname_v1`, `sudo_host_name_max_v1`, `_SC_HOST_NAME_MAX`.
- **Dependencies/integration:** Used by logging/host policy code expecting owned string.
- **Risks/study notes:** Explicit NUL termination guards old libc behavior; fallback max is 255 if `sysconf` unavailable/invalid.

## `sources/base-system/sudo/lib/util/getopt_long.c`
- **Purpose:** Portable `getopt_long` / `getopt_long_only` / optional `getopt` replacement.
- **Key symbols/config:** `GNU_COMPATIBLE`, `REPLACE_GETOPT`, parser flags (`FLAG_PERMUTE`, `FLAG_ALLARGS`, `FLAG_LONGONLY`), globals `optind/optarg/optopt/opterr`.
- **Dependencies/integration:** Core CLI parsing for tools needing GNU-style long options on non-GNU libc.
- **Risks/study notes:** Global parser state is process-global (not thread-safe); argument permutation mutates `argv`; behavior depends on `POSIXLY_CORRECT` and option-string prefixes.

## `sources/base-system/sudo/lib/util/gettime.c`
- **Purpose:** Cross-platform wall, monotonic, and awake-time retrieval.
- **Key symbols/config:** `sudo_gettime_real_v1`, `sudo_gettime_mono_v1`, `sudo_gettime_awake_v1`; clock selection via `SUDO_CLOCK_BOOTTIME`/`SUDO_CLOCK_UPTIME`.
- **Dependencies/integration:** Timing for timeouts, expiration checks, profiling; fallback path logs and degrades to wall clock.
- **Risks/study notes:** Monotonic availability is runtime-checked and cached; fallback to wall clock can allow backward jumps.

## `sources/base-system/sudo/lib/util/getusershell.c`
- **Purpose:** Iterate allowed login shells from system file with defaults.
- **Key symbols/config:** `shellfile` (set to `"/etc/shell"`), `default_shells`, `sudo_setusershell`/`sudo_getusershell`/`sudo_endusershell`.
- **Dependencies/integration:** Used for shell validation logic.
- **Risks/study notes:** Growth path uses `reallocarray(NULL, ...)` instead of resizing existing buffer (likely data-loss/leak bug); path literal is `/etc/shell` (verify target intent vs `/etc/shells`); iterator increments even when returning `NULL`.

## `sources/base-system/sudo/lib/util/gidlist.c`
- **Purpose:** Parse comma-separated GID list into allocated `GETGROUPS_T[]`.
- **Key symbols/config:** `sudo_parse_gids_v1`, optional `basegid` prepending, `sudo_strtoidx`.
- **Dependencies/integration:** CLI/config ingestion of explicit group lists.
- **Risks/study notes:** Duplicates only filtered against `basegid`, not across all parsed entries.

## `sources/base-system/sudo/lib/util/glob.c`
- **Purpose:** Full fallback `glob(3)` implementation when libc lacks it.
- **Key symbols/config:** Enabled under `!HAVE_GLOB`; supports `GLOB_BRACE`, `GLOB_TILDE`, `GLOB_NOCHECK`, `GLOB_LIMIT`.
- **Dependencies/integration:** Path pattern expansion for policy and file matching.
- **Risks/study notes:** Large, security-sensitive parser/matcher; includes resource caps (`GLOB_LIMIT_*`) and non-recursive `*` matching algorithm to avoid quadratic blowups.

## `sources/base-system/sudo/lib/util/gmtime_r.c`
- **Purpose:** `gmtime_r` shim using `gmtime` + `memcpy`.
- **Key symbols/config:** Built when `!HAVE_GMTIME_R`.
- **Dependencies/integration:** Reentrant API compatibility for callers expecting `gmtime_r`.
- **Risks/study notes:** Inherits `gmtime()` global-state side effects and thread-safety limits.

## `sources/base-system/sudo/lib/util/hexchar.c`
- **Purpose:** Convert 2-char hex byte string to integer [0,255].
- **Key symbols/config:** `sudo_hexchar_v1`.
- **Dependencies/integration:** Used by decoders/parsers handling escaped bytes.
- **Risks/study notes:** Strictly requires exactly two valid hex chars; branchy but explicit.

## `sources/base-system/sudo/lib/util/inet_ntop.c`
- **Purpose:** Fallback `inet_ntop` for IPv4/IPv6.
- **Key symbols/config:** Built under `!HAVE_INET_NTOP`; helpers `inet_ntop4`, `inet_ntop6`.
- **Dependencies/integration:** Network address formatting portability.
- **Risks/study notes:** Careful buffer-length checks set `ENOSPC`; IPv6 zero-run compression and IPv4-embedded forms handled manually.

## `sources/base-system/sudo/lib/util/inet_pton.c`
- **Purpose:** Fallback `inet_pton` for IPv4/IPv6.
- **Key symbols/config:** Built under `!HAVE_INET_PTON`; helpers `inet_pton4`, `inet_pton6`.
- **Dependencies/integration:** Network address parsing portability.
- **Risks/study notes:** Strict parser (rejects shorthand forms accepted by legacy `inet_aton`); `EAFNOSUPPORT` on unknown family.

## `sources/base-system/sudo/lib/util/isblank.c`
- **Purpose:** Minimal `isblank` replacement.
- **Key symbols/config:** Built under `!HAVE_ISBLANK`.
- **Dependencies/integration:** Utility dependency for whitespace parsing.
- **Risks/study notes:** Only space/tab by design.

## `sources/base-system/sudo/lib/util/json.c`
- **Purpose:** Incremental JSON emitter with optional pretty/minimal formatting.
- **Key symbols/config:** `json_container`, `sudo_json_*`, `JSON_*` value types.
- **Dependencies/integration:** Structured output generation (logs, diagnostics, APIs).
- **Risks/study notes:** String escaping is byte-oriented (control chars escaped, no UTF-8 validation); rollback logic on append failure is explicit and important.

## `sources/base-system/sudo/lib/util/key_val.c`
- **Purpose:** Build `key=value` heap string.
- **Key symbols/config:** `sudo_new_key_val_v1`.
- **Dependencies/integration:** Env/config pair construction.
- **Risks/study notes:** No escaping/quoting; caller must free.

## `sources/base-system/sudo/lib/util/lbuf.c`
- **Purpose:** Growable line buffer with escaping/quoting and wrapped output.
- **Key symbols/config:** `sudo_lbuf_*`, `LBUF_ESC_*`, `sudo_pow2_roundup`, continuation/indent handling.
- **Dependencies/integration:** Formatting help text, policy output, wrapped config text.
- **Risks/study notes:** Robust overflow checks in expansion; `%n$s` positional support implemented manually (va_list scanning), worth fuzzing.

## `sources/base-system/sudo/lib/util/localtime_r.c`
- **Purpose:** `localtime_r` shim using `localtime` + `memcpy`.
- **Key symbols/config:** Built when `!HAVE_LOCALTIME_R`.
- **Dependencies/integration:** Reentrant API compatibility layer.
- **Risks/study notes:** Same caveat as `gmtime_r` shim regarding global libc state.

## `sources/base-system/sudo/lib/util/locking.c`
- **Purpose:** File/region lock abstraction.
- **Key symbols/config:** `sudo_lock_file_v1`, `sudo_lock_region_v1`; `lockf` branch vs `fcntl` branch.
- **Dependencies/integration:** Coordination for timestamp/log/config file updates.
- **Risks/study notes:** Semantics differ subtly across `lockf` and `fcntl`; unlock path may seek/restore offsets.

## `sources/base-system/sudo/lib/util/logfac.c`
- **Purpose:** Map syslog facility names ↔ numeric constants.
- **Key symbols/config:** `sudo_str2logfac_v1`, `sudo_logfac2str_v1`, static `facilities[]`.
- **Dependencies/integration:** Config parsing and diagnostics formatting.
- **Risks/study notes:** Unknown values return `false`/`NULL`; table is compile-time feature-dependent (`LOG_AUTHPRIV`).

## `sources/base-system/sudo/lib/util/login_max.c`
- **Purpose:** Cached login-name max length query.
- **Key symbols/config:** `sudo_login_name_max_v1`, `_SC_LOGIN_NAME_MAX`, `LOGIN_NAME_MAX` fallback.
- **Dependencies/integration:** Bounds checks for account/login name handling.
- **Risks/study notes:** One-time cache; fallback to POSIX/minimal constants.

## `sources/base-system/sudo/lib/util/logpri.c`
- **Purpose:** Map syslog priority names ↔ numeric constants.
- **Key symbols/config:** `sudo_str2logpri_v1`, `sudo_logpri2str_v1`, includes special `"none"=-1`.
- **Dependencies/integration:** Logging configuration parser/output.
- **Risks/study notes:** Unknown numbers may return `NULL` name.

## `sources/base-system/sudo/lib/util/memrchr.c`
- **Purpose:** Reverse `memchr` fallback.
- **Key symbols/config:** Built under `!HAVE_MEMRCHR`.
- **Dependencies/integration:** Used by line wrapping and reverse scans.
- **Risks/study notes:** Straightforward; returns `NULL` on miss.

## `sources/base-system/sudo/lib/util/mkdir_parents.c`
- **Purpose:** Create/open parent directories securely-ish via `openat`/`mkdirat`.
- **Key symbols/config:** `sudo_open_parent_dir_v1`, `sudo_mkdir_parents_v1`, helper `is_dir`.
- **Dependencies/integration:** Pre-creation path setup for files owned by target uid/gid.
- **Risks/study notes:** Handles `EEXIST` race by reopen; applies optional `fchown`; still sensitive to platform `openat`/`O_NOFOLLOW` behavior.

## `sources/base-system/sudo/lib/util/mkdirat.c`
- **Purpose:** `mkdirat` fallback via temporary `fchdir`.
- **Key symbols/config:** Built when `!HAVE_MKDIRAT`.
- **Dependencies/integration:** Supports directory-relative operations on older systems.
- **Risks/study notes:** `fchdir` approach is process-global and not thread-safe.

## `sources/base-system/sudo/lib/util/mksiglist.c`
- **Purpose:** Host-build generator producing `sudo_sys_siglist[]`.
- **Key symbols/config:** Includes generated `mksiglist.h`.
- **Dependencies/integration:** Build-time tool, not runtime library.
- **Risks/study notes:** Must be compiled for host environment intentionally (not target-config headers).

## `sources/base-system/sudo/lib/util/mksigname.c`
- **Purpose:** Host-build generator producing `sudo_sys_signame[]`.
- **Key symbols/config:** Includes generated `mksigname.h`.
- **Dependencies/integration:** Build-time signal name table generation.
- **Risks/study notes:** Same host/target separation caveat as `mksiglist.c`.

## `sources/base-system/sudo/lib/util/mktemp.c`
- **Purpose:** Fallback secure temp file/dir creators (`mkstemp`/`mkdtemp` variants, `*at` variants).
- **Key symbols/config:** `mktemp_internal`, `TEMPCHARS`, `MIN_X`, random fill via `arc4random_buf`.
- **Dependencies/integration:** Temporary object creation in util and policy code.
- **Risks/study notes:** Requires >=6 trailing `X`; loops on `EEXIST`; validates flags subset; correctness depends on strong RNG and `O_EXCL` semantics.

## `sources/base-system/sudo/lib/util/mmap_alloc.c`
- **Purpose:** `mmap`-backed allocation helpers with stored size header and protect/free helpers.
- **Key symbols/config:** `sudo_mmap_alloc_v1`, `_allocarray`, `_strdup`, `_protect`, `_free`.
- **Dependencies/integration:** Used by large/temporary internal allocations where `mmap` behavior is preferred.
- **Risks/study notes:** Header stores size as `unsigned long`; pointer must be original allocation for free/protect.

## `sources/base-system/sudo/lib/util/multiarch.c`
- **Purpose:** Linux-only helper to rewrite library paths with `<machine>-linux-gnu` multiarch segment.
- **Key symbols/config:** `sudo_stat_multiarch_v1`, `uname`, heuristics for `/lib*` and `/libexec`.
- **Dependencies/integration:** Dynamic module/library path resolution on multiarch distros.
- **Risks/study notes:** Heuristic string replacement may miss uncommon layouts; no-op on non-Linux.

## `sources/base-system/sudo/lib/util/nanosleep.c`
- **Purpose:** `nanosleep` fallback via `select`.
- **Key symbols/config:** Built when `!HAVE_NANOSLEEP`; uses `sudo_gettime_real`, timespec arithmetic helpers.
- **Dependencies/integration:** Sleep/backoff logic portability.
- **Risks/study notes:** Resolution limited by `select`/`timeval`; remainder computation only for `EINTR`.

## `sources/base-system/sudo/lib/util/openat.c`
- **Purpose:** `openat` fallback via `fchdir`.
- **Key symbols/config:** Built when `!HAVE_OPENAT`.
- **Dependencies/integration:** Directory-relative open support for older libc/kernels.
- **Risks/study notes:** Process-wide cwd changes make this non-thread-safe.

## `sources/base-system/sudo/lib/util/parseln.c`
- **Purpose:** Line reader with comment stripping, continuation handling, and whitespace trimming.
- **Key symbols/config:** `sudo_parseln_v2` flags (`PARSELN_COMM_BOL`, `PARSELN_CONT_IGN`), `sudo_pow2_roundup`.
- **Dependencies/integration:** Parsing sudo-style config files and list files.
- **Risks/study notes:** Comment-vs-continuation precedence is explicit; dynamic growth has overflow checks.

## `sources/base-system/sudo/lib/util/pipe2.c`
- **Purpose:** `pipe2` fallback (`pipe` + `fcntl` for `O_CLOEXEC`/`O_NONBLOCK`).
- **Key symbols/config:** Built under `!HAVE_PIPE2`.
- **Dependencies/integration:** Safe pipe creation for subprocess and IPC code.
- **Risks/study notes:** Classic race window exists between `pipe` and `fcntl` on very old systems.

## `sources/base-system/sudo/lib/util/pread.c`
- **Purpose:** `pread` fallback using `lseek` + `read` + restore offset.
- **Key symbols/config:** Built when neither `pread` nor `pread64` exists.
- **Dependencies/integration:** Random-access reads on old platforms.
- **Risks/study notes:** Not atomic w.r.t. concurrent fd users; shared-offset races possible.

## `sources/base-system/sudo/lib/util/progname.c`
- **Purpose:** Program-name abstraction (`getprogname`/`setprogname`) plus normalization helper.
- **Key symbols/config:** `initprogname2`, libtool `lt-` stripping, optional allow-list.
- **Dependencies/integration:** Uniform process name for logs/messages/subsystems.
- **Risks/study notes:** Behavior depends on libc-provided `getprogname`; fallback uses basename of argv0.

## `sources/base-system/sudo/lib/util/pw_dup.c`
- **Purpose:** Deep copy of `struct passwd` in one allocation.
- **Key symbols/config:** Built when `!HAVE_PW_DUP`; macros `PW_SIZE`/`PW_COPY`.
- **Dependencies/integration:** Stable passwd data snapshots independent of NSS buffer lifetimes.
- **Risks/study notes:** Layout varies with `HAVE_LOGIN_CAP_H`; single-block allocation simplifies freeing.

## `sources/base-system/sudo/lib/util/pwrite.c`
- **Purpose:** `pwrite` fallback using `lseek` + `write` + restore offset.
- **Key symbols/config:** Built when neither `pwrite` nor `pwrite64` exists.
- **Dependencies/integration:** Random-access writes on old platforms.
- **Risks/study notes:** Same concurrency caveat as `pread` fallback.

## `sources/base-system/sudo/lib/util/rcstr.c`
- **Purpose:** Tiny reference-counted string facility.
- **Key symbols/config:** `sudo_rcstr_alloc/dup/addref/delref`, internal `struct rcstr { int refcnt; char str[]; }`.
- **Dependencies/integration:** Shared immutable-ish strings across components.
- **Risks/study notes:** Refcount operations are non-atomic (not thread-safe without external sync).

## `sources/base-system/sudo/lib/util/reallocarray.c`
- **Purpose:** Overflow-safe `reallocarray` fallback.
- **Key symbols/config:** `MUL_NO_OVERFLOW`, `sudo_reallocarray`.
- **Dependencies/integration:** Core safe-allocation primitive used widely.
- **Risks/study notes:** Correctly sets `ENOMEM` on multiplication overflow.

## `sources/base-system/sudo/lib/util/realpath.c`
- **Purpose:** `realpath` fallback resolving `.`, `..`, and symlinks.
- **Key symbols/config:** Built under `!HAVE_REALPATH`; uses `PATH_MAX`, `sysconf(_SC_SYMLOOP_MAX)`.
- **Dependencies/integration:** Canonical path handling where libc implementation is missing.
- **Risks/study notes:** Fixed-size `PATH_MAX` buffers can reject long paths; symlink loop limit enforced.

## `sources/base-system/sudo/lib/util/regex.c`
- **Purpose:** Regex compile wrapper with extra validation and optional inline `(?i)` support.
- **Key symbols/config:** `sudo_regex_compile_v1`, `check_pattern`, `parse_num`, fixed `errbuf`.
- **Dependencies/integration:** Safer config/policy regex ingestion.
- **Risks/study notes:** Intentionally rejects problematic repetition/bounds (mitigates libc-specific pathological regex behavior); pattern length capped at 1024.

## `sources/base-system/sudo/lib/util/roundup.c`
- **Purpose:** Next-power-of-two rounding helpers for `unsigned int` and `size_t`.
- **Key symbols/config:** `sudo_pow2_roundup_v1/v2`, builtin-CLZ fast paths.
- **Dependencies/integration:** Buffer growth strategies in parsers/formatters.
- **Risks/study notes:** Guarantees minimum 64; relies on correct word-size compile-time branches.

## `sources/base-system/sudo/lib/util/secure_path.c`
- **Purpose:** Check/open files/dirs with owner and write-permission safety checks.
- **Key symbols/config:** `sudo_secure_*`, status codes (`SUDO_PATH_*`), `sudo_open_conf_path_v1`.
- **Dependencies/integration:** Protects config/plugin/script path handling from writable-path attacks.
- **Risks/study notes:** `sudo_secure_path` uses `stat` (follows symlinks), while secure-open path validates via opened fd (`fstat`) and is stronger.

## `sources/base-system/sudo/lib/util/setgroups.c`
- **Purpose:** Wrapper for `setgroups` with retry on `EINVAL` using `_SC_NGROUPS_MAX`.
- **Key symbols/config:** `sudo_setgroups_v1`.
- **Dependencies/integration:** Privilege drop / identity setup.
- **Risks/study notes:** Silent truncation retry may drop supplementary groups if caller over-supplies.

## `sources/base-system/sudo/lib/util/sha2.c`
- **Purpose:** Internal SHA-224/256/384/512 implementation (FIPS 180-4 style).
- **Key symbols/config:** `SHA*Init/Update/Final/Transform`, endian conversion macros, explicit zeroing.
- **Dependencies/integration:** Digest backend for entropy fallback and any hashing needs without external crypto libs.
- **Risks/study notes:** Security-critical crypto code; verify test vectors and constant-time expectations where relevant.

## `sources/base-system/sudo/lib/util/sig2str.c`
- **Purpose:** `sig2str` fallback (signal number → name), including RT signal naming.
- **Key symbols/config:** `sudo_sig2str`, multiple `sigabbrev_np` source fallbacks.
- **Dependencies/integration:** Human-readable signal reporting.
- **Risks/study notes:** RT naming logic depends on `SIGRTMIN/SIGRTMAX` and `_SC_RTSIG_MAX`; portability around signal tables is delicate.

## `sources/base-system/sudo/lib/util/siglist.in`
- **Purpose:** Source data list for generating signal descriptions (`sudo_sys_siglist`).
- **Key symbols/config:** Ordered aliases (e.g., `ABRT` before `IOT`, `CHLD` before `CLD`) to resolve duplicate numeric mappings.
- **Dependencies/integration:** Consumed by `mksiglist` generation path.
- **Risks/study notes:** Order is semantically important; edits can change alias precedence.

## `sources/base-system/sudo/lib/util/snprintf.c`
- **Purpose:** Portable replacements for `snprintf`/`vsnprintf`/`asprintf`/`vasprintf` (OpenBSD-derived engine).
- **Key symbols/config:** Enabled if libc support missing or `PREFER_PORTABLE_SNPRINTF`; main engine `xxxprintf`.
- **Dependencies/integration:** Central formatting fallback across util library.
- **Risks/study notes:** Large, complex formatter with positional-arg table construction and optional floating-point/wide-char paths; `%n` is disabled by default (`NO_PRINTF_PERCENT_N`) as hardening.

## `sources/base-system/sudo/lib/util/str2sig.c`
- **Purpose:** `str2sig` fallback (name/number → signal number), includes aliases and RT parsing.
- **Key symbols/config:** `sudo_str2sig`, `sigaliases[]`, `sigabbrev_np` fallback matrix.
- **Dependencies/integration:** CLI/config parsing of signal specifiers.
- **Risks/study notes:** RT offset parsing only handles single digit after `RTMIN+` / `RTMAX-` in this implementation.

## `sources/base-system/sudo/lib/util/strlcat.c`
- **Purpose:** `strlcat` fallback.
- **Key symbols/config:** Built under `!HAVE_STRLCAT`.
- **Dependencies/integration:** Safe bounded string concatenation primitive.
- **Risks/study notes:** Return semantics follow BSD `strlcat` (used for truncation detection).

## `sources/base-system/sudo/lib/util/strlcpy.c`
- **Purpose:** `strlcpy` fallback.
- **Key symbols/config:** Built under `!HAVE_STRLCPY`.
- **Dependencies/integration:** Safe bounded copy primitive.
- **Risks/study notes:** Return value is source length for truncation detection.

## `sources/base-system/sudo/lib/util/strndup.c`
- **Purpose:** `strndup` fallback.
- **Key symbols/config:** Built under `!HAVE_STRNDUP`.
- **Dependencies/integration:** Bounded string duplication helper.
- **Risks/study notes:** Straightforward; caller owns returned memory.

## `sources/base-system/sudo/lib/util/strnlen.c`
- **Purpose:** `strnlen` fallback.
- **Key symbols/config:** Built under `!HAVE_STRNLEN`.
- **Dependencies/integration:** Safe length checks in parsers/formatters.
- **Risks/study notes:** Minimal linear scan with explicit max bound.

