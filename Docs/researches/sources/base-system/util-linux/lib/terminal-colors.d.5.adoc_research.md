# Research: sources/base-system/util-linux/lib/terminal-colors.d.5.adoc

Source group: `group-009240-5bee3695f308`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/lib/netaddrq.c`
- **Purpose:** Builds and maintains per-interface IPv4/IPv6 address lists from netlink events, assigns quality ratings, and selects “best” addresses.
- **Key symbols/config:** `max_ifaces=12`, `evaluate_ip_quality()`, `callback_addrq()`, `ul_netaddrq_bestaddr()`, `ul_netaddrq_get_best_ipp()`, debug mask `ULNETADDRQ_DEBUG_*`.
- **Dependencies:** `netlink` abstractions (`ul_nl_data`, `ul_nl_addr_*`), kernel rtnetlink constants, util-linux list/debug helpers.
- **Integration role:** Consumer layer on top of `lib/netlink.c`; intended for tools needing stable “best address” selection across address churn.
- **Risks:** O(N²)-ish behavior guarded only by low `max_ifaces`; non-thread-safe shared list mutations; assumes callbacks handle soft errors safely; static debug string buffer in `ip_rating_as_string()`.
- **Study notes:** Understand event flow (`RTM_NEWADDR/DELADDR`) + rating threshold semantics; test program demonstrates selection strategies (`BESTOFALL`, `GOOD`, etc.).

### `sources/base-system/util-linux/lib/netlink.c`
- **Purpose:** Low-level netlink socket open/request/process loop for address events; parses `ifaddrmsg`/attributes into `ul_nl_addr`.
- **Key symbols/config:** `ul_nl_open()`, `ul_nl_request_dump()`, `ul_nl_process()`, `process_addr()`, `ul_nl_addr_dup/free/ntop`, debug mask `ULNETLINK_DEBUG_*`.
- **Dependencies:** Linux netlink/rtnetlink APIs, util-linux debug/strutils/nls.
- **Integration role:** Base transport/parser reused by higher-level consumers (`netaddrq`).
- **Risks:** Static `ifname`/`addr_str` buffers are not thread-safe; callback contract is strict (non-zero may abort flow); `IFA_CACHEINFO` logging references `ifa_prefered` but code sets only `ifa_valid`.
- **Study notes:** Verify return code semantics (`UL_NL_DONE`, `UL_NL_SOFT_ERROR`, `UL_NL_WOULDBLOCK`) before integrating custom callbacks.

### `sources/base-system/util-linux/lib/pager.c`
- **Purpose:** Spawns pager process (typically `less`), redirects stdout/stderr to it, handles lifecycle and signal-safe teardown.
- **Key symbols/config:** `pager_open()`, `pager_open_header()`, `pager_close()`, `pager_is_enabled()`, `LESS`/`LV` env setup, `PAGER_ENABLE`.
- **Dependencies:** POSIX process/signal/pipe APIs, util-linux env/tty/string helpers.
- **Integration role:** Shared output UX helper for CLI tools needing optional paging and frozen headers.
- **Risks:** Global singleton `pager_process` (not reentrant/thread-safe); signal choreography is delicate; behavior differs when pager exits early (`SIGPIPE` path).
- **Study notes:** `pager_is_enabled(UL_PAGER_AUTO)` is policy gate; `pager_open_header()` adds `less --header` semantics.

### `sources/base-system/util-linux/lib/path.c`
- **Purpose:** Core path-context abstraction (`path_cxt`) for prefixed/rooted file I/O with `openat`/`fstatat` style operations and typed read/write helpers.
- **Key symbols/config:** `ul_new_path()`, prefix+dir handling, `ul_path_open/read/stat/...`, formatted `...f` variants, dialect hooks, ENOENT redirect hook.
- **Dependencies:** util-linux `fileutils`, `all-io`, `strutils`, debug; libc/POSIX FS APIs.
- **Integration role:** Foundation utility used by higher-level subsystems (`procfs`, `sysfs`) to avoid path concatenation and improve testability via prefixes.
- **Risks:** Context state is mutable/shared (not thread-safe); return conventions mix negative errno-style and raw syscall-style in places; path buffer size limits can trigger `ENAMETOOLONG`.
- **Study notes:** Important to track when `pc==NULL` path bypass is used; redirect-on-ENOENT enables parent fallback logic in sysfs consumers.

### `sources/base-system/util-linux/lib/pidfd-utils.c`
- **Purpose:** Validates/obtains pidfds, including pidfs filesystem checks and optional inode matching.
- **Key symbols/config:** `pfd_is_pidfs()`, `ul_get_valid_pidfd()`, `_or_err` variant, optional `USE_PIDFD_INO_SUPPORT`.
- **Dependencies:** `pidfd_open`, `fstatfs/statx`, fs magic constants.
- **Integration role:** Safety wrapper for tools operating on process handles with pid reuse protection.
- **Risks:** `_or_err` APIs terminate process via `err()`; when inode support enabled, mismatch returns `ESRCH`; `pidfd_get_inode()` exits fatally on failure.
- **Study notes:** Caller should choose non-fatal `ul_get_valid_pidfd()` when library-style error propagation is needed.

### `sources/base-system/util-linux/lib/pidutils.c`
- **Purpose:** Parses `pid[:pidfd_inode]` strings with policy flags for zero/negative PIDs.
- **Key symbols/config:** `ul_parse_pid_str()`, `ul_parse_pid_str_or_err()`, flags `UL_PID_ZERO`, `UL_PID_NEGATIVE`.
- **Dependencies:** `ul_strtou64`, `strtoimax`, nls/err.
- **Integration role:** Shared argument parser for process-targeting commands.
- **Risks:** Mutates input string (`*end = '\0'` after inode parse); requires writable buffer; strict range checks may reject legacy edge cases.
- **Study notes:** Pass `pfd_ino==NULL` to ignore inode suffix; use `_or_err` only in CLI frontends that may exit.

### `sources/base-system/util-linux/lib/plymouth-ctrl.c`
- **Purpose:** Directly talks to `plymouthd` over abstract UNIX socket for basic commands (ping/quit).
- **Key symbols/config:** `open_un_socket_and_connect()`, `plymouth_command()`, command bytes (`MAGIC_PING`, `MAGIC_QUIT`) and ACK handling.
- **Dependencies:** UNIX sockets, poll/read/write helpers, plymouth protocol constants.
- **Integration role:** Avoids fork/exec of external plymouth tools and races with daemon replacement.
- **Risks:** Limited command coverage; 1s read timeout may cause false negatives; ignores detailed protocol errors.
- **Study notes:** Uses `SO_PASSCRED`; SIGPIPE ignored around write/read window.

### `sources/base-system/util-linux/lib/procfs.c`
- **Purpose:** Procfs-specific helpers layered over `path_cxt` for process metadata, task/fd iteration, and lightweight `/proc` scans.
- **Key symbols/config:** `ul_new_procfs_path()`, `procfs_process_get_*`, `procfs_process_next_tid/fd`, `procfs_dirent_*`, `fd_is_procfs()`.
- **Dependencies:** `path.c`, procfs path constants, statfs magic, parsing utilities.
- **Integration role:** Reusable proc-reader for ps-like and process-introspection features.
- **Risks:** `read_procfs_file()` null-byte normalization plus forced trailing NUL may alter raw data semantics; parsing `/proc/<pid>/stat` is fragile around comm field formatting.
- **Study notes:** Dialect object stores per-process context; iterative APIs auto-open/close directories around enumeration loops.

### `sources/base-system/util-linux/lib/pty-session.c`
- **Purpose:** PTY container/proxy loop: parent bridges stdio↔child PTY, handles signals via `signalfd`, supports logging callbacks.
- **Key symbols/config:** `ul_pty_setup()`, `ul_pty_signals_setup()`, `ul_pty_init_slave()`, `ul_pty_proxy_master()`, callback struct (`log_stream_activity`, `child_die`, etc.).
- **Dependencies:** `openpty`, `poll`, `signalfd`, termios/ioctl, util-linux timing/io helpers.
- **Integration role:** Core for secure PTY-isolated sessions (e.g., `su --pty`, `script`-style logging).
- **Risks:** Complex async state machine; global signal-mask side effects if misused; non-interactive piped input explicitly “not well supported”.
- **Study notes:** Buffered stdin→child writes and EOF drain logic are central to avoiding racey shell startup behavior.

### `sources/base-system/util-linux/lib/pwdutils.c`
- **Purpose:** User/group lookup utilities by name/ID with allocation helpers and simpler convenience APIs.
- **Key symbols/config:** `xgetpwuid()`, `xgetuserpw()`, `xgetgroup()`, `xgetlogin()`, `ul_getgrp_str()`, `ul_getuserpw_str()`.
- **Dependencies:** NSS libc APIs (`getpw*`, `getgr*`), util-linux string/xalloc helpers.
- **Integration role:** Shared identity resolution for CLI tools.
- **Risks:** Callers must free returned struct+buffer pairs for `xget*` APIs; mixed reentrant/non-reentrant API usage (`getpwnam` vs `getpwnam_r`) across functions.
- **Study notes:** `xgetlogin()` intentionally avoids trusting `getlogin(3)` semantics.

### `sources/base-system/util-linux/lib/randutils.c`
- **Purpose:** Random byte generator with layered fallback: `getrandom()` → `/dev/urandom|/dev/random` → libc PRNG mixing.
- **Key symbols/config:** `ul_random_get_bytes()`, `ul_random_tell_source()`, source enum `UL_RAND_*`, retry constants.
- **Dependencies:** kernel RNG/syscalls, device files, libc PRNG functions.
- **Integration role:** Common entropy provider for non-cryptographic and best-effort random needs.
- **Risks:** Final fallback is weak (`UL_RAND_WEAK`); blocking/entropy starvation retries limited; quality depends on platform features.
- **Study notes:** Caller should inspect returned source and enforce policy if strong randomness is required.

### `sources/base-system/util-linux/lib/selinux-utils.c`
- **Purpose:** Minimal SELinux helper wrappers for fscreate context, access checks, and default context lookup.
- **Key symbols/config:** `ul_setfscreatecon_from_file()`, `ul_selinux_has_access()`, `ul_selinux_get_default_context()`.
- **Dependencies:** libselinux (`context`, `label`, `selinux` APIs).
- **Integration role:** Opt-in SELinux integration points for label-aware tools.
- **Risks:** APIs return coarse success/failure; caller must manage returned `user_cxt`/`cxt` ownership correctly.
- **Study notes:** `ul_selinux_has_access()` returns denied + user context for diagnostics/policy guidance.

### `sources/base-system/util-linux/lib/sha1.c`
- **Purpose:** Embedded SHA-1 implementation (public domain).
- **Key symbols/config:** `ul_SHA1Init/Update/Final/Transform`, convenience `ul_SHA1()`.
- **Dependencies:** None beyond libc.
- **Integration role:** Legacy hashing support.
- **Risks:** SHA-1 is cryptographically broken for collision resistance; only suitable for non-security-sensitive compatibility uses.
- **Study notes:** Includes memory wipe attempts; classic unrolled round macros.

### `sources/base-system/util-linux/lib/sha256.c`
- **Purpose:** Embedded SHA-256 digest implementation and helper `ul_SHA256()`.
- **Key symbols/config:** internal `struct sha256`, `processblock()`, `sha256_update/sum`.
- **Dependencies:** None beyond libc.
- **Integration role:** Stronger hash primitive for utility code without external crypto deps.
- **Risks:** Homegrown crypto code requires careful review against edge-case/constant-time expectations (if used in security-sensitive paths).
- **Study notes:** Straightforward FIPS180-3 style implementation, not a full crypto framework.

### `sources/base-system/util-linux/lib/shells.c`
- **Purpose:** Reads/queries valid login shells (`/etc/shells` + vendor overlays when configured).
- **Key symbols/config:** `print_shells()`, `is_known_shell()`, optional libeconf path (`HAVE_LIBECONF && USE_VENDORDIR`).
- **Dependencies:** libc `getusershell*` or libeconf/syslog.
- **Integration role:** Shared shell policy checks in account/session tools.
- **Risks:** Behavior differs by build-time config; econf parse failures degrade availability.
- **Study notes:** Vendor-aware mode prioritizes merged config directories; fallback uses classic libc shell database iteration.

### `sources/base-system/util-linux/lib/signames.c`
- **Purpose:** Maps signal names↔numbers, including realtime signal parsing (`RTMIN+N`/`RTMAX-N`).
- **Key symbols/config:** `signame_to_signum()`, `signum_to_signame()`, `get_signame_by_idx()`, static `ul_signames[]`.
- **Dependencies:** signal constants, util-linux case-insensitive helpers.
- **Integration role:** CLI parsing/formatting for signal-oriented commands.
- **Risks:** Platform-dependent signal set and aliases can be ambiguous.
- **Study notes:** Accepts optional `SIG` prefix; RT parsing guards bounds.

### `sources/base-system/util-linux/lib/strutils.c`
- **Purpose:** Large shared string/number parsing and formatting toolkit.
- **Key symbols/config:** size parsing (`ul_parse_size`), bool parsing (`ul_strtobool`), numeric converters (`ul_strto*`), option-list parsers (`ul_optstr_*`), formatting helpers (`size_to_human_string`, `xstrmode`), concatenation helpers.
- **Dependencies:** libc, util-linux ctype/pathnames/bitops/nls.
- **Integration role:** Foundational utility layer used across many commands/libs.
- **Risks:** Mixed error conventions and `err()/errx()` terminating helpers can surprise library callers; locale-dependent decimal parsing can affect behavior.
- **Study notes:** Distinguish pure parsers (return errno-style) from `*_or_err` wrappers (exit process).

### `sources/base-system/util-linux/lib/strv.c`
- **Purpose:** Dynamic NULL-terminated string-vector helpers (copy, split, join, push/extend/remove/reverse).
- **Key symbols/config:** `ul_strv_new/copy/free`, `ul_strv_split/join`, `ul_strv_push/extend/remove`.
- **Dependencies:** libc + `strutils` split utilities.
- **Integration role:** Ergonomic vector operations for option/build-list handling.
- **Risks:** Non-thread issues are caller-owned; ownership conventions (consume vs extend) must be followed to avoid leaks/double frees.
- **Study notes:** Supports sentinel `(const char*)-1` skip behavior in varargs constructors.

### `sources/base-system/util-linux/lib/swapprober.c`
- **Purpose:** Builds a blkid probe constrained to swap superblocks and validates expected swap version.
- **Key symbols/config:** `get_swap_prober()`, blkid superblock flags/filter, `SWAP_VERSION` check.
- **Dependencies:** libblkid, swap header constants, nls/warn.
- **Integration role:** Reusable swap-device validation stage for swap-management tools.
- **Risks:** Ambiguous probe results handled as warning+failure; only SWAPSPACE2 supported.
- **Study notes:** Returns initialized `blkid_probe` on success; caller owns `blkid_free_probe()`.

### `sources/base-system/util-linux/lib/sysfs.c`
- **Purpose:** Sysfs block-device abstraction on top of `path_cxt`: devno/name/path mapping, partition/whole-disk logic, SCSI traversal, DM privacy checks.
- **Key symbols/config:** `ul_new_sysfs_path()`, `sysfs_blkdev_get_wholedisk()`, `sysfs_devname_to_devno()`, `sysfs_devno_is_dm_hidden/private()`, SCSI helpers, ENOENT redirect to parent.
- **Dependencies:** `path.c`, sysfs/proc paths, stat/io helpers, parsing utils.
- **Integration role:** Core device metadata backend used by storage utilities.
- **Risks:** Sysfs topology heuristics (DM UUID patterns, partition detection) are kernel/convention dependent; many path-based operations can race with hotplug.
- **Study notes:** Parent redirection is critical for partition attributes inherited from whole disk; DM special-casing is intentional and nuanced.

### `sources/base-system/util-linux/lib/terminal-colors.d.5.adoc`
- **Purpose:** Manpage documenting `terminal-colors.d` config format and precedence.
- **Key symbols/config:** filename precedence (`name@term.type` specificity), types (`disable`, `enable`, `scheme`), env vars `NO_COLOR`, `TERMINAL_COLORS_DEBUG`.
- **Dependencies:** Documentation includes utility-specific scheme semantics and standard paths.
- **Integration role:** User/admin contract for color behavior across util-linux tools.
- **Risks:** Misconfigured broad `disable` files can unexpectedly suppress colors globally.
- **Study notes:** User config under `$XDG_CONFIG_HOME`/`$HOME/.config` overrides `/etc`.

### `sources/base-system/util-linux/lib/timer.c`
- **Purpose:** Timeout helper abstraction using POSIX timers when available, else `setitimer` fallback.
- **Key symbols/config:** `setup_timer()`, `cancel_timer()`, compile-time `HAVE_TIMER_CREATE`.
- **Dependencies:** signals, timer APIs, `ul_timer` struct.
- **Integration role:** Shared timeout mechanism for operations requiring alarm-style interruption.
- **Risks:** Repeated signal delivery (intentional) requires idempotent handlers; fallback mode differs in semantics (`SA_RESETHAND`).
- **Study notes:** Design explicitly mitigates races where one-shot signal fires before syscall enters blocking state.

### `sources/base-system/util-linux/lib/timeutils.c`
- **Purpose:** Parses human timestamps/durations and formats absolute/relative times (ISO-8601 variants, short display).
- **Key symbols/config:** `ul_parse_timestamp()`, `parse_sec()`, `strtimespec_iso()/strtime_iso()`, `strtimespec_relative()`, `get_gmtoff()`.
- **Dependencies:** libc time APIs, `strutils`, locale behavior.
- **Integration role:** Central time parsing/formatting backend for CLI options and output.
- **Risks:** Locale/timezone sensitive parsing/formatting; wide accepted syntax surface increases edge-case complexity.
- **Study notes:** Supports absolute, relative (`+5min`, `ago`), and epoch (`@...`) forms with optional subsecond parsing.

### `sources/base-system/util-linux/lib/ttyutils.c`
- **Purpose:** Terminal metadata helpers: dimensions, tty path/name, default TERM derivation.
- **Key symbols/config:** `get_terminal_dimension/width()`, `get_terminal_name()`, `get_terminal_default_type()`, platform-specific defaults.
- **Dependencies:** tty ioctls, env vars (`COLUMNS`, `LINES`, `TERM`), optional `getttynam`.
- **Integration role:** Common terminal capability/context utility for interactive tools.
- **Risks:** `get_terminal_type()` currently returns `-EINVAL` when `TERM` exists (looks inverted); callers should verify expected contract.
- **Study notes:** S/390 special-case terminal defaults are embedded.

### `sources/base-system/util-linux/lib/xxhash.c`
- **Purpose:** Translation unit that instantiates xxHash implementation from bundled `xxhash.h`.
- **Key symbols/config:** Defines `XXH_STATIC_LINKING_ONLY` and `XXH_IMPLEMENTATION`.
- **Dependencies:** Upstream xxHash single-header implementation.
- **Integration role:** Provides high-performance non-cryptographic hash functions to util-linux components.
- **Risks:** None in wrapper itself; behavior/version tied to vendored header snapshot.
- **Study notes:** No local logic beyond macro-controlled inclusion.

