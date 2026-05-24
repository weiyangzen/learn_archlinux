# Research: sources/base-system/shadow/lib/xprefix_getpwnam.c

Source group: `group-004433-8f2563a199fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/lib/port.c`
- **Purpose:** Parses `/etc/porttime` and enforces tty/user/time login restrictions via `isttytime()`.
- **Important symbols/config:** `PORTS`, `PORT_IDS`, `PORT_TTY`, `PORT_TIMES`, `PORT_DAY()`, `portcmp()`, `getportent()`, `getttyuser()`.
- **Dependencies:** Custom string/token helpers (`strsep2ls_a`, `stpsep`, `strprefix`), `localtime()`, `fgets_a()`.
- **Integration role:** Called by login/auth flows to allow/deny access based on terminal and schedule.
- **Risks:** Uses static buffers/structs (not thread-safe); malformed entries are often skipped silently (`goto next`); wildcard semantics are special-cased for `"SU"`.
- **Study notes:** Day mask parsing (`Su/Mo/.../Al/Wk`) and wrap-around time windows (`start > end`) are core behavior.

## `sources/base-system/shadow/lib/port.h`
- **Purpose:** Declares `/etc/porttime` data model and limits.
- **Important symbols/config:** `PORTS`, `PORT_IDS`, `PORT_TTY`, `PORT_TIMES`, `PORT_DAY(day)`, `struct port`, `struct pt_time`.
- **Dependencies:** Consumed by `port.c` and callers through `prototypes.h`.
- **Integration role:** Shared contract for tty/time access checks.
- **Risks:** Hard limits can truncate real-world large entries.
- **Study notes:** `t_days` bitmask uses Sunday bit 0.

## `sources/base-system/shadow/lib/prefix_flag.c`
- **Purpose:** Implements `--prefix` support to redirect passwd/group/shadow/subid/login.defs paths without chroot.
- **Important symbols/config:** `process_prefix_flag()`, `prefix_get*()` wrappers, global `*_db_file`, `pw_setdbname()/gr_setdbname()/spw_setdbname()`.
- **Dependencies:** `pwio/groupio/shadowio/sgroupio/subordinateio`, `getdef`, logging, `xaprintf`.
- **Integration role:** Lets tools operate on alternate filesystem trees (image/rootfs staging).
- **Risks:** Globals + static `FILE*` are process-global (non-thread-safe); drops privileges immediately when prefix is used; memory allocated for path strings is never freed (process-lifetime).
- **Study notes:** Behavior differs from `--root`: path redirection only, no namespace isolation.

## `sources/base-system/shadow/lib/prototypes.h`
- **Purpose:** Central private/public-ish function prototype index for libshadow internals.
- **Important symbols/config:** Prototypes for auth, file DB APIs, SELinux, PAM/non-PAM branches, subid NSS hooks, utility wrappers (`xget*`).
- **Dependencies:** Pulls many headers (`pwd.h`, `grp.h`, `shadow.h`, commonio, sgrp, etc.).
- **Integration role:** De facto module map and compile-time feature surface.
- **Risks:** Large umbrella header increases coupling and rebuild scope; feature guards can hide APIs per build.
- **Study notes:** Best entry point to understand available subsystems and conditional compilation paths.

## `sources/base-system/shadow/lib/pwauth.c`
- **Purpose:** Non-PAM password verification path (`pw_auth`).
- **Important symbols/config:** `pw_auth()`, `PROMPT`, `getdef_str("LOGIN_STRING")`, optional `SKEY`.
- **Dependencies:** `agetpass`, `pw_encrypt`, `erase_pass`, `stprintf_a`.
- **Integration role:** Used by non-PAM commands needing direct password prompt + hash check.
- **Risks:** Locale/prompt formatting and terminal behavior rely on `agetpass`; S/KEY fallback logic is legacy and complex.
- **Study notes:** Empty stored password bypasses prompt by design.

## `sources/base-system/shadow/lib/pwauth.h`
- **Purpose:** Declares `pw_auth()` when `!USE_PAM`.
- **Important symbols/config:** `#ifndef USE_PAM`.
- **Dependencies:** Included by modules like `pwdcheck.c`.
- **Integration role:** Compile-time switch point between PAM and internal auth.
- **Risks:** None beyond feature-guard mismatch.
- **Study notes:** Minimal shim header.

## `sources/base-system/shadow/lib/pwd2spwd.c`
- **Purpose:** Converts `struct passwd` to baseline `struct spwd`.
- **Important symbols/config:** `pwd_to_spwd()`, `SHADOW_SP_FLAG_UNSET`.
- **Dependencies:** `<pwd.h>`, shadow field semantics from `defines.h`.
- **Integration role:** Used when shadow entry must be synthesized from passwd data.
- **Risks:** Returns pointer to static struct (overwritten on next call).
- **Study notes:** Initializes aging fields to unset/default sentinel values.

## `sources/base-system/shadow/lib/pwd_init.c`
- **Purpose:** Hardens process state before password DB modifications.
- **Important symbols/config:** `pwd_init()`, many `setrlimit()` calls, `signal(..., SIG_IGN)`, `umask(077)`.
- **Dependencies:** POSIX rlimit/signal APIs.
- **Integration role:** Reduces chance of core dumps/interruption during critical account file writes.
- **Risks:** Aggressive global process changes may surprise callers if reused in long-lived process.
- **Study notes:** Explicitly disables core dumps and ignores common terminating signals.

## `sources/base-system/shadow/lib/pwdcheck.c`
- **Purpose:** Non-PAM caller password verification helper.
- **Important symbols/config:** `passwd_check()`, `getspnam()`, `pw_auth()`, `SYSLOG`.
- **Dependencies:** `pwauth`, `shadowlog`.
- **Integration role:** Common “re-auth current user” step before privileged account operations.
- **Risks:** Sleeps/fails hard (`exit`) inside helper; not library-pure.
- **Study notes:** Uses shadow password if available, otherwise provided passwd string.

## `sources/base-system/shadow/lib/pwio.c`
- **Purpose:** `commonio` adapter for `/etc/passwd` CRUD/locking/sorting.
- **Important symbols/config:** `passwd_ops`, `passwd_db`, `pw_lock/open/update/remove/close/unlock/sort`.
- **Dependencies:** `commonio`, parser `sgetpwent`, validator `valid_field`, `putpwent`.
- **Integration role:** Core backend for account-modifying tools.
- **Risks:** Validation length checks may reject long entries; global db state is not thread-safe.
- **Study notes:** `pw_sort()` orders by numeric UID.

## `sources/base-system/shadow/lib/pwio.h`
- **Purpose:** Public API for passwd DB operations.
- **Important symbols/config:** `pw_*` function declarations.
- **Dependencies:** `<pwd.h>`, `<stdbool.h>`.
- **Integration role:** Interface used by command binaries and helpers.
- **Risks:** API exposes global DB model (single active context).
- **Study notes:** Complements `pwio.c` directly.

## `sources/base-system/shadow/lib/pwmem.c`
- **Purpose:** Deep-copy and secure-free helpers for `struct passwd`.
- **Important symbols/config:** `__pw_dup()`, `pw_free()`, `strzero()` password wipe.
- **Dependencies:** alloc helpers, `memzero` helpers.
- **Integration role:** Prevents use-after-static-buffer and enables ownership-safe handling.
- **Risks:** libc-extension passwd fields are intentionally not copied.
- **Study notes:** Error paths call `pw_free()` for partial allocations.

## `sources/base-system/shadow/lib/readpassphrase.c`
- **Purpose:** OpenBSD-style secure passphrase reader with tty/signal handling.
- **Important symbols/config:** `readpassphrase()`, `RPP_*` flags, signal capture/replay, echo disable/restore.
- **Dependencies:** `termios`, `sigaction`, `/dev/tty`, `read()`.
- **Integration role:** Reusable low-level input primitive for password prompts.
- **Risks:** Signal complexity; caller must provide buffer and handle truncation behavior.
- **Study notes:** Restarts after job-control signals (`SIGTSTP/TTIN/TTOU`).

## `sources/base-system/shadow/lib/readpassphrase.h`
- **Purpose:** Declares `readpassphrase` and mode flags.
- **Important symbols/config:** `RPP_ECHO_ON`, `RPP_REQUIRE_TTY`, `RPP_STDIN`, etc.
- **Dependencies:** `<sys/types.h>`.
- **Integration role:** API contract for secure prompt consumers.
- **Risks:** None.
- **Study notes:** Compatible with BSD usage patterns.

## `sources/base-system/shadow/lib/remove_tree.c`
- **Purpose:** Recursive delete of directory trees using *at() syscalls.
- **Important symbols/config:** `remove_tree()`, internal `remove_tree_at()`, `openat/fstatat/unlinkat`.
- **Dependencies:** dirent/stat APIs, `streq`.
- **Integration role:** Used by account cleanup tasks (home/mail tree removal flows).
- **Risks:** Stops on first error; symlink-safe for directory descent (`O_NOFOLLOW`) but still destructive.
- **Study notes:** `remove_root` flag controls whether top directory is removed.

## `sources/base-system/shadow/lib/root_flag.c`
- **Purpose:** Implements `--root` option via `chroot()`.
- **Important symbols/config:** `process_root_flag()`, `change_root()`.
- **Dependencies:** logging, `strprefix/streq`, privilege drop (`setreuid/setregid`), `chroot/chdir`.
- **Integration role:** Allows running tools inside alternate root namespace.
- **Risks:** Requires absolute path; process-global irreversible environment change; privilege-dropping errors are fatal.
- **Study notes:** Semantics differ from `--prefix` (real chroot vs file path rewrite).

## `sources/base-system/shadow/lib/run_part.c`
- **Purpose:** Executes all regular files/symlinks in a directory with `ACTION`/`SUBJECT` env.
- **Important symbols/config:** `run_parts()`, `run_part()`, `scandir(alphasort)`, `execv`.
- **Dependencies:** fork/wait/stat, logging, `aprintf`.
- **Integration role:** Hook framework for post-change scripts.
- **Risks:** Uses raw `wait()` status directly (not decoded with `WEXITSTATUS`); executes symlinks; no executable-bit check beyond exec failure.
- **Study notes:** Stops on first failing script and logs script name.

## `sources/base-system/shadow/lib/run_part.h`
- **Purpose:** Declares `run_parts()`.
- **Important symbols/config:** Single function prototype.
- **Dependencies:** none.
- **Integration role:** Header for hook-execution callers.
- **Risks:** none.
- **Study notes:** Minimal.

## `sources/base-system/shadow/lib/salt.c`
- **Purpose:** Builds crypt salt/settings string based on configured hash method and cost/rounds.
- **Important symbols/config:** `crypt_make_salt()`, method branches (`DES/MD5/SHA256/SHA512/BCRYPT/YESCRYPT`), `USE_XCRYPT_GENSALT`, rounds bounds.
- **Dependencies:** `getdef_*`, random helpers `csrand/csrand_interval`, optional `crypt_gensalt`.
- **Integration role:** Central password-hash parameter generator for new/updated passwords.
- **Risks:** Build-time feature matrix affects valid methods; fallback custom gensalt uses `l64a`/concatenation; invalid method silently falls back to DES after warning.
- **Study notes:** Enforces min/max rounds/cost and supports random range selection from `login.defs`.

## `sources/base-system/shadow/lib/selinux.c`
- **Purpose:** SELinux integration for file creation context and permission checks.
- **Important symbols/config:** `set_selinux_file_context()`, `reset_selinux_file_context()`, `check_selinux_permit()`, cached `selabel_hnd`.
- **Dependencies:** libselinux APIs, optional audit APIs, logging.
- **Integration role:** Ensures created files get proper labels; checks passwd-class permissions.
- **Risks:** Global cached state not thread-safe; permissive mode converts many failures to non-fatal.
- **Study notes:** Registers custom SELinux log callback to audit/syslog.

## `sources/base-system/shadow/lib/semanage.c`
- **Purpose:** Manage SELinux login mappings (add/modify/delete) through libsemanage transactions.
- **Important symbols/config:** `set_seuser()`, `del_seuser()`, `semanage_init()`, transaction commit flow.
- **Dependencies:** libsemanage/libselinux, logging, reset of selabel handle.
- **Integration role:** Called by user-management commands when SELinux user mapping options are used.
- **Risks:** Heavy failure surface (policy store access, commit); partial failures return generic `1`.
- **Study notes:** Distinguishes local mappings from policy-defined mappings on delete.

## `sources/base-system/shadow/lib/setugid.c`
- **Purpose:** Sets process gid/groups/uid for authenticated user session.
- **Important symbols/config:** `setup_groups()`, `change_uid()`, `setup_uid_gid()`, optional `CONSOLE_GROUPS`.
- **Dependencies:** `setgid/initgroups/setuid`, `add_groups()` when non-PAM.
- **Integration role:** Critical privilege drop transition during login/su.
- **Risks:** Ordering is security-sensitive; logs and returns on failures but leaves caller responsible for aborting.
- **Study notes:** Non-PAM path may append console groups before `setuid`.

## `sources/base-system/shadow/lib/setupenv.c`
- **Purpose:** Initializes login environment and cwd for user session.
- **Important symbols/config:** `setup_env()`, `HOME/SHELL/USER/LOGNAME/PATH`, non-PAM `MAIL` + `ENVIRON_FILE`.
- **Dependencies:** `getdef_*`, `addenv`, `fgets_a` helpers, filesystem/chdir.
- **Integration role:** Post-auth session bootstrap.
- **Risks:** Exits on missing home unless `DEFAULT_HOME`; simple env-file parser does not handle shell quoting/escapes.
- **Study notes:** PATH supports both `PATH=...` and raw value forms in config.

## `sources/base-system/shadow/lib/sgroupio.c`
- **Purpose:** `commonio` backend for `/etc/gshadow` (shadow groups).
- **Important symbols/config:** `sgr_*` API, `gshadow_db`, `__sgr_dup/sgr_free`, `sgr_sort()` wrt group DB.
- **Dependencies:** `commonio`, `sgetsgent/putsgent`, `getdef_bool("FORCE_SHADOW")`.
- **Integration role:** Secure group admin/member/password metadata persistence.
- **Risks:** Complex deep-copy/free paths; global db context; conditional compile `SHADOWGRP`.
- **Study notes:** Password fields are zeroed before free via `strzero`.

## `sources/base-system/shadow/lib/sgroupio.h`
- **Purpose:** Declares gshadow DB API.
- **Important symbols/config:** `sgr_open/lock/update/remove/...`.
- **Dependencies:** `shadow/gshadow/sgrp.h`.
- **Integration role:** Interface for group-management tools.
- **Risks:** none specific.
- **Study notes:** Available only with `SHADOWGRP` build support.

## `sources/base-system/shadow/lib/shadowio.c`
- **Purpose:** `commonio` backend for `/etc/shadow`.
- **Important symbols/config:** `spw_*` operations, `shadow_db`, parser `sgetspent`, optional TCB lock/open wrappers.
- **Dependencies:** `commonio`, `getdef`, optional `tcbfuncs`.
- **Integration role:** Core shadow password aging/password hash persistence.
- **Risks:** Global state; TCB conditional paths add privilege-switch complexity.
- **Study notes:** `spw_sort()` aligns shadow ordering to passwd ordering unless TCB mode.

## `sources/base-system/shadow/lib/shadowio.h`
- **Purpose:** Declares shadow DB API.
- **Important symbols/config:** `spw_lock/open/update/remove/close/unlock/sort`.
- **Dependencies:** `defines.h`.
- **Integration role:** Header used across account management code.
- **Risks:** none specific.
- **Study notes:** Mirrors `shadowio.c`.

## `sources/base-system/shadow/lib/shadowlog.c`
- **Purpose:** Very small logging context holder (`progname`, log fd).
- **Important symbols/config:** `log_set_progname/get_progname`, `log_set_logfd/get_logfd`.
- **Dependencies:** stdio.
- **Integration role:** Shared sink for user-visible and error logs across library.
- **Risks:** Global mutable state; not thread-safe.
- **Study notes:** Defaults to `"libshadow"` and `stderr`.

## `sources/base-system/shadow/lib/shadowlog.h`
- **Purpose:** Declares shadow logging helpers.
- **Important symbols/config:** function prototypes above.
- **Dependencies:** `<stdio.h>`.
- **Integration role:** Common include for messaging.
- **Risks:** none.
- **Study notes:** include guard is `_LOG_H`.

## `sources/base-system/shadow/lib/shadowmem.c`
- **Purpose:** Deep-copy and secure-free for `struct spwd`.
- **Important symbols/config:** `__spw_dup()`, `spw_free()`.
- **Dependencies:** alloc helpers, `strzero`.
- **Integration role:** Ownership-safe manipulation of shadow entries.
- **Risks:** Only standard spwd fields copied; extensions ignored.
- **Study notes:** Password hash memory is wiped before free.

## `sources/base-system/shadow/lib/shell.c`
- **Purpose:** Exec helper for launching user shell/program with login-style argv[0].
- **Important symbols/config:** `shell()`, auto `arg0` as `-Basename(file)`, fallback execute via `/bin/sh`.
- **Dependencies:** `Basename`, `stprintf_a`, `execle/access`.
- **Integration role:** Final exec transition in login/su-like flows.
- **Risks:** If target is readable/executable but lacks shebang, it is run via `sh - file` (legacy behavior).
- **Study notes:** Returns errno-style error after printing via `perror`.

## `sources/base-system/shadow/lib/sizeof.h`
- **Purpose:** Utility macros for type/size/count operations.
- **Important symbols/config:** `countof`, `sizeof_a`, `STRLEN`, `WIDTHOF`, `memberof`.
- **Dependencies:** C extensions (`typeof`), optional `<stdcountof.h>`.
- **Integration role:** Shared compile-time metaprogramming helpers.
- **Risks:** GNU/C extension reliance may reduce portability.
- **Study notes:** `ssizeof()` returns `ssize_t` literal-sized expression.

## `sources/base-system/shadow/lib/spawn.c`
- **Purpose:** Fork/exec/wait wrapper for running external commands.
- **Important symbols/config:** `run_command()`, returns 0/-1 and child status via pointer, `E_CMD_NOTFOUND/E_CMD_NOEXEC`.
- **Dependencies:** `fork/execve/waitpid`, logging.
- **Integration role:** Used by modules like SSSD cache flush.
- **Risks:** Caller must decode `status`; uses process-global `environ` when envp is NULL.
- **Study notes:** Child prints detailed execution failures before `_exit`.

## `sources/base-system/shadow/lib/sssd.c`
- **Purpose:** Optional cache invalidation for SSSD after passwd/group changes.
- **Important symbols/config:** `sssd_flush_cache()`, flags `SSSD_DB_PASSWD|SSSD_DB_GROUP`, command `/usr/sbin/sss_cache`.
- **Dependencies:** `run_command`, stat/wait macros, syslog.
- **Integration role:** Post-update consistency hook for NSS environments.
- **Risks:** Soft-fails if binary missing; returns failure on abnormal exit.
- **Study notes:** Builds `-U`/`-G` argument string dynamically.

## `sources/base-system/shadow/lib/sssd.h`
- **Purpose:** Declares SSSD flush API with no-op inline when disabled.
- **Important symbols/config:** `SSSD_DB_PASSWD`, `SSSD_DB_GROUP`, `sssd_flush_cache`.
- **Dependencies:** `attr.h`.
- **Integration role:** Lets callers invoke unconditionally across feature builds.
- **Risks:** none.
- **Study notes:** Disabled build returns success (`0`) always.

## `sources/base-system/shadow/lib/strtoday.c`
- **Purpose:** Parses day values from either integer days-since-epoch or `YYYY-MM-DD`.
- **Important symbols/config:** `strtoday()`, helper `get_date()`, `dategm()`, return conventions `-1/-2`.
- **Dependencies:** `str2sl`, `strptime`, `timegm`, `DAY`.
- **Integration role:** Date input normalization for expiration/aging tools.
- **Risks:** Time conversion edge cases around `timegm` failure and platform differences.
- **Study notes:** `-1` indicates empty/null; `-2` indicates parse failure.

## `sources/base-system/shadow/lib/sub.c`
- **Purpose:** Implements subsystem logins via `chroot` to user home when shell starts with `*`.
- **Important symbols/config:** `subsystem()`, `MAX_DEPTH` recursion guard.
- **Dependencies:** `chroot/chdir`, syslog.
- **Integration role:** Legacy restricted-environment login mode.
- **Risks:** Chroot handling is security-sensitive; fatal exits on errors.
- **Study notes:** Maintains static recursion depth to prevent loops.

## `sources/base-system/shadow/lib/subordinateio.c`
- **Purpose:** Full read/write/query/allocation engine for `/etc/subuid` and `/etc/subgid`, with optional NSS subid backend.
- **Important symbols/config:** `sub_uid_*`, `sub_gid_*`, `have_range/find_range/find_free_range`, `new_subid_range/release_subid_range`, `list_owner_ranges`, `find_subid_owners`.
- **Dependencies:** `commonio`, `getdef`, passwd lookup helpers, optional `subid_nss_ops`.
- **Integration role:** Critical for user namespaces and container delegation workflows.
- **Risks:** Complex range splitting/merging logic; opens/closes db in helpers; behavior differs when NSS backend is active (`EOPNOTSUPP` for local writes).
- **Study notes:** Supports identity matching by username or numeric UID and can normalize by UID (`SUB_*_STORE_BY_UID`).

## `sources/base-system/shadow/lib/subordinateio.h`
- **Purpose:** Declares subordinate ID APIs (when `ENABLE_SUBIDS`).
- **Important symbols/config:** open/lock/add/remove/query/free helpers for uid/gid ranges.
- **Dependencies:** `subid.h`.
- **Integration role:** Shared interface for user/group management commands.
- **Risks:** Feature-gated; callers must handle absence in builds without subids.
- **Study notes:** Provides both policy checks (`want_subuid_file`) and mutation APIs.

## `sources/base-system/shadow/lib/sulog.c`
- **Purpose:** Logs `su` attempts to syslog and optional `SULOG_FILE`.
- **Important symbols/config:** `sulog()`, `getdef_str("SULOG_FILE")`.
- **Dependencies:** time/localtime, file append/fsync, gid switching.
- **Integration role:** Auditing/accountability for privilege escalation attempts.
- **Risks:** Temporarily switches gid to 0 for file creation semantics; fatal exit if unable to switch back.
- **Study notes:** Log line format: `SU MM/DD HH:MM +/- tty old-new`.

## `sources/base-system/shadow/lib/sysconf.c`
- **Purpose:** Safe wrappers for system limits with defaults.
- **Important symbols/config:** `login_name_max_size()`, `ngroups_max_size()`, fallback constants.
- **Dependencies:** `sysconf`.
- **Integration role:** Provides robust size bounds to allocation/validation code.
- **Risks:** `sysconf(-1)` ambiguity is handled as fallback.
- **Study notes:** Defaults: `LOGIN_NAME_MAX=256`, `NGROUPS_MAX=65536`.

## `sources/base-system/shadow/lib/sysconf.h`
- **Purpose:** Declares sysconf helper wrappers.
- **Important symbols/config:** two function prototypes.
- **Dependencies:** `<stddef.h>`.
- **Integration role:** Shared utility header.
- **Risks:** none.
- **Study notes:** Tiny, modern include guard style.

## `sources/base-system/shadow/lib/tcbfuncs.c`
- **Purpose:** Manages TCB shadow-per-user directory/file lifecycle and privilege transitions.
- **Important symbols/config:** `shadowtcb_drop_priv/gain_priv/set_user/create/move/remove`, path hashing, symlink strategy, `TCB_DIR`, `TCB_FMT`.
- **Dependencies:** libtcb, filesystem ops, `getdef`, `shadowio`, logging.
- **Integration role:** Alternate secure shadow storage backend when `USE_TCB` is enabled.
- **Risks:** Very high complexity around rename/chown/chmod/symlink invariants; many fatal security-sensitive error paths.
- **Study notes:** Uses staged ownership/mode changes to keep account locked on unsafe states.

## `sources/base-system/shadow/lib/tcbfuncs.h`
- **Purpose:** Declares TCB status enum and API.
- **Important symbols/config:** `shadowtcb_status`, function prototypes.
- **Dependencies:** `<sys/types.h>`.
- **Integration role:** Interface for callers needing TCB operations.
- **Risks:** none.
- **Study notes:** Return type is explicit success/failure enum, not errno.

## `sources/base-system/shadow/lib/ttytype.c`
- **Purpose:** Sets `TERM` env from tty-to-type mapping file if unset.
- **Important symbols/config:** `ttytype()`, config key `TTYTYPE_FILE`.
- **Dependencies:** `fgets_a`, token helpers, `addenv`.
- **Integration role:** Session environment enrichment during login.
- **Risks:** Simple parser; ignores malformed lines silently.
- **Study notes:** Skips if `TERM` already present.

## `sources/base-system/shadow/lib/typetraits.h`
- **Purpose:** Compile-time type trait and numeric limit macros.
- **Important symbols/config:** `is_signed/is_unsigned`, `type_max/type_min`, `is_same_type`, `QChar_of`.
- **Dependencies:** `sizeof.h`, GNU builtins/extensions.
- **Integration role:** Utility metaprogramming across newer code.
- **Risks:** Macro-heavy; potential subtle type-evaluation pitfalls.
- **Study notes:** `QChar_of` uses `_Generic` for string pointer qualification.

## `sources/base-system/shadow/lib/tz.c`
- **Purpose:** Non-PAM helper returning `TZ=...` string from file or default.
- **Important symbols/config:** `tz()`, default `"TZ=CST6CDT"`.
- **Dependencies:** file I/O, `stpsep`.
- **Integration role:** Legacy timezone env setup path.
- **Risks:** Default timezone string may be locale-specific/legacy.
- **Study notes:** Returns pointer to static buffer for file-read case.

## `sources/base-system/shadow/lib/ulimit.c`
- **Purpose:** Sets file size hard+soft limit in 512-byte blocks.
- **Important symbols/config:** `set_filesize_limit(int blocks)`.
- **Dependencies:** `setrlimit(RLIMIT_FSIZE)`.
- **Integration role:** Policy enforcement helper for login/session controls.
- **Risks:** Integer multiplication `512L * blocks` assumes sane input range.
- **Study notes:** Thin wrapper; returns raw `setrlimit` result.

## `sources/base-system/shadow/lib/user_busy.c`
- **Purpose:** Detects whether a user is “busy” (active processes/sessions), mainly for safe deletion/modification.
- **Important symbols/config:** `user_busy()`, Linux `/proc` scan (`check_status()`), non-Linux utmp fallback.
- **Dependencies:** procfs parsing, `get_pid`, optional subid checks (`have_sub_uids`), logging.
- **Integration role:** Guard before destructive account operations.
- **Risks:** Best-effort and racy by nature; proc parsing can miss short-lived tasks; namespace logic adds complexity.
- **Study notes:** Linux path also filters to same chroot by comparing `/proc/<pid>/root` to `/`.

## `sources/base-system/shadow/lib/utmp.c`
- **Purpose:** Session accounting: update utmp/wtmp, record failures, count active sessions, get session host.
- **Important symbols/config:** `update_utmp()`, `record_failure()`, `active_sessions_count()`, `get_session_host()`, `prepare_utmp()`.
- **Dependencies:** utmpx APIs, networking (`getaddrinfo`), `write_full`, config `FTMP_FILE`.
- **Integration role:** Login lifecycle audit/state tracking.
- **Risks:** Platform-struct variability handled via many `#if`; matching current session is heuristic.
- **Study notes:** `prepare_utmp` reconstructs canonical entry and derives `ut_id` from tty when needed.

## `sources/base-system/shadow/lib/valid.c`
- **Purpose:** Timing-hardened-ish password validation helper using `pw_encrypt`.
- **Important symbols/config:** `valid()`, dummy salt `"xx"` for absent users.
- **Dependencies:** `pw_encrypt`, passwd struct.
- **Integration role:** Used in legacy auth paths to compare supplied password to stored hash.
- **Risks:** Legacy DES-salt assumptions in comments; behavior depends on `pw_encrypt` implementation.
- **Study notes:** Intentionally encrypts even for missing users to reduce user-enumeration timing signals.

## `sources/base-system/shadow/lib/write_full.c`
- **Purpose:** Reliable full-buffer write wrapper over `write(2)`.
- **Important symbols/config:** `write_full()`, EINTR retry loop.
- **Dependencies:** unistd/errno.
- **Integration role:** Used where fixed-size records must be appended atomically from caller perspective.
- **Risks:** Can still produce partial writes before eventual failure; caller must remediate.
- **Study notes:** Returns simple `0/-1`.

## `sources/base-system/shadow/lib/xgetXXbyYY.c`
- **Purpose:** Generic template implementing safe `xget*` wrappers around libc lookup functions.
- **Important symbols/config:** macro-generated `x<function>()`, optional reentrant path, dynamic buffer growth, `DUP_FUNCTION`.
- **Dependencies:** macro-provided function names/types, alloc helpers, shadow logging.
- **Integration role:** Prevents static-buffer corruption issues when PAM/modules call libc lookups.
- **Risks:** Template complexity; behavior depends on correct macro setup in includers.
- **Study notes:** On OOM, logs and exits (`exit(13)`).

## `sources/base-system/shadow/lib/xgetgrgid.c`
- **Purpose:** Instantiates template for `xgetgrgid`.
- **Important symbols/config:** `FUNCTION_NAME getgrgid`, `DUP_FUNCTION __gr_dup`.
- **Dependencies:** `groupio.h`, `xgetXXbyYY.c`.
- **Integration role:** Safe group-by-gid lookup returning owned copy.
- **Risks:** Inherits template exit-on-OOM behavior.
- **Study notes:** Uses reentrant function path (`HAVE_FUNCTION_R 1`).

## `sources/base-system/shadow/lib/xgetgrnam.c`
- **Purpose:** Instantiates template for `xgetgrnam`.
- **Important symbols/config:** `FUNCTION_NAME getgrnam`.
- **Dependencies:** `groupio.h`, template.
- **Integration role:** Safe group-by-name lookup.
- **Risks:** same as template.
- **Study notes:** Returns duplicated `struct group` for caller ownership.

## `sources/base-system/shadow/lib/xgetpwnam.c`
- **Purpose:** Instantiates template for `xgetpwnam`.
- **Important symbols/config:** `FUNCTION_NAME getpwnam`, `DUP_FUNCTION __pw_dup`.
- **Dependencies:** `pwio.h`, template.
- **Integration role:** Safe passwd lookup by username.
- **Risks:** same as template.
- **Study notes:** Reentrant lookup enabled.

## `sources/base-system/shadow/lib/xgetpwuid.c`
- **Purpose:** Instantiates template for `xgetpwuid`.
- **Important symbols/config:** `FUNCTION_NAME getpwuid`.
- **Dependencies:** `pwio.h`, template.
- **Integration role:** Safe passwd lookup by uid.
- **Risks:** same as template.
- **Study notes:** Used where UID-based identity resolution is needed.

## `sources/base-system/shadow/lib/xgetspnam.c`
- **Purpose:** Instantiates template for `xgetspnam`.
- **Important symbols/config:** `FUNCTION_NAME getspnam`, `HAVE_FUNCTION_R (defined HAVE_GETSPNAM_R)`.
- **Dependencies:** `shadowio.h`, template.
- **Integration role:** Safe shadow lookup by name.
- **Risks:** Build-dependent reentrant support; otherwise falls back to non-reentrant + dup.
- **Study notes:** Important for shadow hash handling safety in PAM-adjacent flows.

## `sources/base-system/shadow/lib/xprefix_getpwnam.c`
- **Purpose:** Instantiates template for `xprefix_getpwnam` (prefix-aware passwd lookup wrapper).
- **Important symbols/config:** `FUNCTION_NAME prefix_getpwnam`, `HAVE_FUNCTION_R HAVE_FGETPWENT_R`.
- **Dependencies:** `pwio.h`, template, prefix subsystem.
- **Integration role:** Owned-copy lookup when `--prefix` is active.
- **Risks:** Depends on prefix getter implementation using file iteration.
- **Study notes:** Keeps same memory-safety contract as other `xget*` wrappers.

## `sources/base-system/shadow/lib/yesno.c`
- **Purpose:** Parses yes/no user input with optional read-only auto-no behavior.
- **Important symbols/config:** `yes_or_no()`, fallback `rpmatch()` via prefix check.
- **Dependencies:** `getline`, `strcaseprefix`.
- **Integration role:** Interactive confirmation utility for account tools.
- **Risks:** Locale-neutral fallback is simplistic (`y`/`n` prefix only).
- **Study notes:** In read-only mode it prints `"No"` and returns false without reading input.

