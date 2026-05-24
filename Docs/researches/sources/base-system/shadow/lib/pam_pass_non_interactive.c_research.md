# Research: sources/base-system/shadow/lib/pam_pass_non_interactive.c

Source group: `group-004432-1033cb667e16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/.indent.pro`
- **Purpose:** Local code-style profile for `indent`.
- **Key symbols/config:** `-kr` (K&R style), `-i8` (8-space indent), `-bad`, `-pcs`, `-l80` (80-col line target).
- **Dependencies/integration:** Used by maintainers/tools, referenced in `EXTRA_DIST`.
- **Risks/study notes:** Not build-critical; drift from current manual style is possible if auto-formatting is mixed.

### `sources/base-system/shadow/lib/Makefile.am`
- **Purpose:** Automake recipe building `libshadow.la` and selecting conditional sources/features.
- **Key symbols/config:** `USE_PAM`, `WITH_TCB`, `WITH_BTRFS`, `ENABLE_LASTLOG`, `ENABLE_LOGIND`, `WITH_LIBBSD`, `HAVE_VENDORDIR`; flags via `AM_CPPFLAGS`, `libshadow_la_CFLAGS`, `LIBADD_DLOPEN`.
- **Dependencies/integration:** Central assembly point for almost all library compilation units; controls fallback implementations (`freezero`, `readpassphrase`) when `libbsd` is absent.
- **Risks/study notes:** Feature-matrix complexity is high; conditional source omissions can create unresolved symbols or behavior differences across distros.

### `sources/base-system/shadow/lib/addgrps.c`
- **Purpose:** Adds supplementary groups from comma/colon-separated names.
- **Key symbols/config:** `add_groups()`, `agetgroups()`, `LSEARCH`, `setgroups()`, gated out when `USE_PAM`.
- **Dependencies/integration:** Uses NSS `getgrnam`, logging via `log_get_logfd`, string helpers (`streq`, `strchrscnt`).
- **Risks/study notes:** Unknown groups are warned and skipped; partial success behavior may surprise callers. Non-PAM-only path.

### `sources/base-system/shadow/lib/adds.c`
- **Purpose:** Translation unit exporting inline arithmetic helpers.
- **Key symbols/config:** `addsl2`, `addslN` extern-inline linkage.
- **Dependencies/integration:** Backed by `adds.h`; used by expiry/time math.
- **Risks/study notes:** Behavior is defined in header; this file exists mainly for symbol emission/linking.

### `sources/base-system/shadow/lib/adds.h`
- **Purpose:** Overflow-aware signed-long summation helpers.
- **Key symbols/config:** `addsl(...)` macro, `addsl2`, `addslN`; sets `errno` (`EOVERFLOW`, `EDOM`).
- **Dependencies/integration:** Uses internal `QSORT` macro and `countof`.
- **Risks/study notes:** `addslN` sorts operands for safer accumulation but mutates input array; callers must not assume preserved order.

### `sources/base-system/shadow/lib/age.c`
- **Purpose:** Password/account expiration handling and user warning prompts.
- **Key symbols/config:** `expire()`, `agecheck()`, `PASSWD_PROGRAM`; uses `isexpired()`.
- **Dependencies/integration:** Closes passwd/group/shadow streams, forks and execs `passwd`, uses `setup_uid_gid`.
- **Risks/study notes:** Hard-exits on many failures; relies on external `/bin/passwd` semantics and status codes.

### `sources/base-system/shadow/lib/agetpass.c`
- **Purpose:** Secure password input into allocated memory, with secure erase API.
- **Key symbols/config:** `agetpass_internal`, `agetpass`, `agetpass_stdin`, `erase_pass`; `PASS_MAX+2` truncation detection trick.
- **Dependencies/integration:** `readpassphrase`, `freezero`, allocator wrappers.
- **Risks/study notes:** Caller must `erase_pass()` exactly once; double erase is undefined by contract.

### `sources/base-system/shadow/lib/agetpass.h`
- **Purpose:** Public API for password capture/cleanup.
- **Key symbols/config:** `ATTR_MALLOC(erase_pass)` annotation on `agetpass`.
- **Dependencies/integration:** Pulls `attr.h` + `defines.h` for attributes/constants.
- **Risks/study notes:** API assumes returned buffer size contract (`PASS_MAX+2`) for erase routine.

### `sources/base-system/shadow/lib/attr.h`
- **Purpose:** Compiler-attribute portability shim.
- **Key symbols/config:** `MAYBE_UNUSED`, `NORETURN`, `format_attr`, `ATTR_ACCESS`, `ATTR_ALLOC_SIZE`, `ATTR_MALLOC`, etc.
- **Dependencies/integration:** Widely included by library and tools for diagnostics/optimization hints.
- **Risks/study notes:** Compiler-version guards (notably GCC-only malloc attribute) can create subtle static-analysis differences.

### `sources/base-system/shadow/lib/audit_help.c`
- **Purpose:** Linux audit logging helpers (`WITH_AUDIT` path).
- **Key symbols/config:** `audit_help_open`, `audit_logger`, `audit_logger_with_group`, `audit_logger_message`, global `audit_fd`.
- **Dependencies/integration:** `libaudit`, shadow logging, lifecycle events for user/group operations.
- **Risks/study notes:** Fails hard for non-kernel-capability errors; event formatting correctness matters for compliance tooling.

### `sources/base-system/shadow/lib/basename.c`
- **Purpose:** Internal basename-like utility (`Basename`) independent of libc variants.
- **Key symbols/config:** `Basename(const char*)` returns pointer into input via `stprcspn`.
- **Dependencies/integration:** Used where stable basename behavior is needed.
- **Risks/study notes:** Aborts on `NULL`; no allocation/copy (lifetime tied to input string).

### `sources/base-system/shadow/lib/bit.c`
- **Purpose:** Out-of-line definitions for inline bit helpers.
- **Key symbols/config:** `bit_ceilul`, `bit_ceil_wrapul`, `leading_zerosul`.
- **Dependencies/integration:** Implements symbols from `bit.h`.
- **Risks/study notes:** Functional logic is in header; this file is linkage support.

### `sources/base-system/shadow/lib/bit.h`
- **Purpose:** Bit operations for sizing/masking and leading-zero count.
- **Key symbols/config:** `ULONG_WIDTH`, `bit_ceilul`, `bit_ceil_wrapul`, `leading_zerosul`.
- **Dependencies/integration:** Used in RNG/rejection-sampling code (`csrand`).
- **Risks/study notes:** `bit_ceilul` on `0` would be problematic, so callers should prefer `bit_ceil_wrapul` for safe zero handling.

### `sources/base-system/shadow/lib/btrfs.c`
- **Purpose:** Btrfs subvolume operations and subvolume detection.
- **Key symbols/config:** `btrfs_create_subvolume`, `btrfs_remove_subvolume`, `btrfs_is_subvolume`, `is_btrfs`.
- **Dependencies/integration:** Invokes `env btrfs subvolume ...` through `run_command`; uses stat/statfs and btrfs inode magic checks.
- **Risks/study notes:** External command dependency (`/usr/bin/env`, `btrfs` in `PATH`); behavior and exit codes rely on userspace tooling.

### `sources/base-system/shadow/lib/btrfs.h`
- **Purpose:** Public interface for Btrfs helpers.
- **Key symbols/config:** APIs gated by `#ifdef WITH_BTRFS`.
- **Dependencies/integration:** Consumers compile conditionally with feature flag.
- **Risks/study notes:** Callers must guard feature presence to avoid missing-symbol issues in non-Btrfs builds.

### `sources/base-system/shadow/lib/cast.h`
- **Purpose:** Minimal `const_cast` macro using C11 `_Generic`.
- **Key symbols/config:** `const_cast(T, p)`.
- **Dependencies/integration:** Utility macro for type adaptation.
- **Risks/study notes:** Narrow form; only handles exact generic match patterns.

### `sources/base-system/shadow/lib/chkhash.c`
- **Purpose:** Validate shadow password hash field formats.
- **Key symbols/config:** `is_valid_hash`, `match_regex`; supports yescrypt, bcrypt, SHA-512/256, MD5, DES; handles leading `!`.
- **Dependencies/integration:** Used for policy/sanity checks when reading or setting hashes.
- **Risks/study notes:** Regex correctness is security-sensitive; repeated `regcomp` per check has overhead.

### `sources/base-system/shadow/lib/chkhash.h`
- **Purpose:** Header for hash validation API.
- **Key symbols/config:** `bool is_valid_hash(const char *hash)`.
- **Dependencies/integration:** Lightweight dependency for callers performing preflight validation.
- **Risks/study notes:** Include guard naming differs from newer style but functionally fine.

### `sources/base-system/shadow/lib/chkname.c`
- **Purpose:** Validate user/group names and classify invalidity.
- **Key symbols/config:** `allow_bad_names`, `is_valid_user_name`, `is_valid_group_name`; sets `errno` (`EINVAL`, `EILSEQ`, `EOVERFLOW`).
- **Dependencies/integration:** Uses `login_name_max_size()`, `GROUP_NAME_MAX_LENGTH`, ASCII helpers.
- **Risks/study notes:** Global mutable `allow_bad_names` affects behavior process-wide; strict character policy plus Samba-style trailing `$` exception.

### `sources/base-system/shadow/lib/chkname.h`
- **Purpose:** Public declarations for name validation.
- **Key symbols/config:** `is_valid_user_name`, `is_valid_group_name`.
- **Dependencies/integration:** Consumed by account/group management code paths.
- **Risks/study notes:** No explicit exposure of `allow_bad_names`; behavior can still be modified externally via global.

### `sources/base-system/shadow/lib/chowndir.c`
- **Purpose:** Recursive ownership changes in a directory tree.
- **Key symbols/config:** `chown_tree()`, recursive `chown_tree_at()` using `openat/fstatat/fchownat`.
- **Dependencies/integration:** Supports selective remap based on old/new uid/gid with `-1` sentinel semantics.
- **Risks/study notes:** Stops on first error; symlinks are not followed (`AT_SYMLINK_NOFOLLOW`), which is safer but may differ from admin expectations.

### `sources/base-system/shadow/lib/chowntty.c`
- **Purpose:** Reassign stdin tty ownership/mode at login.
- **Key symbols/config:** `chown_tty`, config keys `TTYGROUP`, `TTYPERM`.
- **Dependencies/integration:** Pulls group via `getgr_nam_gid`, logs failures, exits unless filesystem is read-only.
- **Risks/study notes:** Fail-fast behavior can block login on tty permission errors.

### `sources/base-system/shadow/lib/cleanup.c`
- **Purpose:** Small LIFO-ish cleanup function stack for rollback/reporting.
- **Key symbols/config:** `do_cleanups`, `add_cleanup`, `del_cleanup`, fixed stack size `CLEANUP_FUNCTIONS=10`, `cleanup_pid`.
- **Dependencies/integration:** Meant to be registered with `atexit`; used by user/group mutation workflows.
- **Risks/study notes:** Fixed-size stack with assert-based overflow detection; not thread-safe.

### `sources/base-system/shadow/lib/cleanup_group.c`
- **Purpose:** Group-related cleanup/report handlers (logging, audit, unlock).
- **Key symbols/config:** `cleanup_report_*`, `cleanup_unlock_group`, `cleanup_unlock_gshadow`.
- **Dependencies/integration:** Integrates with `groupio/sgroupio`, syslog, optional audit.
- **Risks/study notes:** Unlock failure paths only report; they do not retry/recover.

### `sources/base-system/shadow/lib/cleanup_user.c`
- **Purpose:** User/passwd/shadow cleanup/report handlers.
- **Key symbols/config:** `cleanup_report_add_user`, `cleanup_report_mod_passwd`, unlock helpers for passwd/shadow DBs.
- **Dependencies/integration:** `pwio`, `shadowio`, audit and syslog hooks.
- **Risks/study notes:** Similar to group cleanup: failure is visible but corrective action is limited.

### `sources/base-system/shadow/lib/commonio.c`
- **Purpose:** Core generic DB engine for passwd/group/shadow-like flat files with lock/open/edit/write semantics.
- **Key symbols/config:** `commonio_lock/open/update/remove/close/unlock`, lockfile PID protocol, backup creation (`name-`), optional `lckpwdf`, NIS placement policy.
- **Dependencies/integration:** Central substrate for `pwio/groupio/shadowio`; hooks (`cio_*`) inject type-specific parse/put/dup/free.
- **Risks/study notes:** Complex error handling and global lock count; race/consistency behavior around stale lockfiles and NSS cache flushes is a critical audit area.

### `sources/base-system/shadow/lib/commonio.h`
- **Purpose:** Interfaces and data models for `commonio`.
- **Key symbols/config:** `commonio_db`, `commonio_entry`, `commonio_ops`; function declarations for lifecycle and sorting.
- **Dependencies/integration:** Required by DB-specific wrappers.
- **Risks/study notes:** Bitfield flags and pointer ownership contracts are subtle; misuse can cause leaks/corruption.

### `sources/base-system/shadow/lib/console.c`
- **Purpose:** Decide whether a tty is a trusted console for policy checks.
- **Key symbols/config:** `console()`, helper `is_listed`, config key `CONSOLE` (inline list or file path).
- **Dependencies/integration:** Used by login/root access policy logic.
- **Risks/study notes:** Fail-open defaults (`def=true`) intentionally avoid lockout but widen access when config is broken.

### `sources/base-system/shadow/lib/copydir.c`
- **Purpose:** Recursive tree copy preserving metadata with optional uid/gid remap.
- **Key symbols/config:** `copy_tree`, internal handlers for dirs/files/symlinks/specials/hardlinks; ACL/SELinux optional paths.
- **Dependencies/integration:** Used for home directory skeleton copy/migration tasks.
- **Risks/study notes:** Large, security-sensitive surface: symlink/hardlink handling, partial-copy failure states, and metadata propagation must be tested carefully.

### `sources/base-system/shadow/lib/csrand.c`
- **Purpose:** Cryptographically secure random generation and uniform bounded sampling.
- **Key symbols/config:** `csrand`, `csrand_uniform`, `csrand_interval`; fast 32-bit interval algorithm + slow masked rejection.
- **Dependencies/integration:** Uses `getentropy/getrandom/arc4random_buf` fallbacks then `/dev/urandom`.
- **Risks/study notes:** Exits process on entropy failure; interval code correctness is crucial for unbiased ID/token generation.

### `sources/base-system/shadow/lib/defines.h`
- **Purpose:** Global compatibility/constants umbrella for libshadow.
- **Key symbols/config:** i18n macros (`_`), file paths, `DAY/WEEK`, `PASS_MAX`, `shadow_getenv`, common headers.
- **Dependencies/integration:** Included almost everywhere; establishes foundational compile-time environment.
- **Risks/study notes:** Wide include surface can hide dependencies; macro overrides can change behavior globally.

### `sources/base-system/shadow/lib/encrypt.c`
- **Purpose:** Wrapper around `crypt()` with algorithm-sanity checks.
- **Key symbols/config:** `pw_encrypt(clear,salt)`; rejects suspected fallback-DES when modern `$id$` salt requested.
- **Dependencies/integration:** Used by password-setting paths.
- **Risks/study notes:** Static buffer for 13-char DES return is legacy; caller handling of `NULL` and errno is important.

### `sources/base-system/shadow/lib/env.c`
- **Purpose:** Controlled environment construction/sanitization for login/session commands.
- **Key symbols/config:** `initenv`, `addenv`, `set_env`, `sanitize_env`; forbidden prefix lists and noslash locale list.
- **Dependencies/integration:** Session setup path; can replace `environ`.
- **Risks/study notes:** Global mutable state (`newenvp/newenvc`) and in-place `environ` surgery are not thread-safe.

### `sources/base-system/shadow/lib/exit_if_null.c`
- **Purpose:** Out-of-line anchor for allocation-failure abort helper.
- **Key symbols/config:** `exit_if_null_`.
- **Dependencies/integration:** Used by x* allocator wrappers/macros.
- **Risks/study notes:** Real behavior in header; this file is for linkage.

### `sources/base-system/shadow/lib/exit_if_null.h`
- **Purpose:** Fail-fast utility to exit on `NULL` allocation return.
- **Key symbols/config:** `exit_if_null(p)` macro preserving type; `exit_if_null_` prints error and exits code `13`.
- **Dependencies/integration:** Supports `xmalloc`-style wrappers.
- **Risks/study notes:** Process-terminating behavior is intentional; unsuitable in libraries expecting recoverable OOM paths.

### `sources/base-system/shadow/lib/exitcodes.h`
- **Purpose:** Standard exit-code catalog for shadow tools.
- **Key symbols/config:** `E_NOPERM`, `E_USAGE`, `E_CMD_NOEXEC`, `E_CMD_NOTFOUND`, etc.
- **Dependencies/integration:** Shared by command binaries and helper routines.
- **Risks/study notes:** Comments note overlap with `EXIT_FAILURE`; semantics are historical, not fully orthogonal.

### `sources/base-system/shadow/lib/faillog.h`
- **Purpose:** `struct faillog` format definition.
- **Key symbols/config:** `fail_cnt`, `fail_max`, `fail_line`, `fail_time`, `fail_locktime`.
- **Dependencies/integration:** Backing data model for `failure.c`.
- **Risks/study notes:** On-disk structure compatibility matters; field sizes are ABI-sensitive.

### `sources/base-system/shadow/lib/failure.c`
- **Purpose:** Maintain and enforce login failure counters (`FAILLOG_FILE`).
- **Key symbols/config:** `failure`, `failcheck`, `failprint`, `too_many_failures`.
- **Dependencies/integration:** Login/auth flow hooks, syslog warnings, localized display.
- **Risks/study notes:** Uses UID-indexed random-access file without explicit locking; concurrent updates can race.

### `sources/base-system/shadow/lib/failure.h`
- **Purpose:** API declarations for failure logging/checking.
- **Key symbols/config:** `failure`, `failcheck`, `failprint`.
- **Dependencies/integration:** Included by authentication/login front-ends.
- **Risks/study notes:** Return type `int` for boolean-ish outcomes is legacy.

### `sources/base-system/shadow/lib/fd.c`
- **Purpose:** Defend against closed-stdio FD attacks by ensuring fds 0/1/2 are open.
- **Key symbols/config:** `check_fds`, internal `check_fd`.
- **Dependencies/integration:** Called early in privileged executables.
- **Risks/study notes:** Assumes `open("/dev/null")` returns expected fd; aborts otherwise.

### `sources/base-system/shadow/lib/fields.c`
- **Purpose:** Validate and interactively modify text fields.
- **Key symbols/config:** `valid_field_`, `change_field`.
- **Dependencies/integration:** Used by passwd/group entry editing paths.
- **Risks/study notes:** `change_field` trims whitespace and can blank fields via space input; UX and validation coupling worth testing.

### `sources/base-system/shadow/lib/fields.h`
- **Purpose:** Header for field validation/edit APIs.
- **Key symbols/config:** `valid_field(field, illegal)` macro wrapper.
- **Dependencies/integration:** Used in entry serialization checks (e.g., `group_put`).
- **Risks/study notes:** Macro string concatenation form is unusual but intentional.

### `sources/base-system/shadow/lib/find_new_gid.c`
- **Purpose:** Allocate unused GID in configured ranges.
- **Key symbols/config:** `find_new_gid`, range loaders from `login.defs`, optional preferred GID, NSS collision checks.
- **Dependencies/integration:** `groupio` local scan + `prefix_getgrgid` remote/NSS check.
- **Risks/study notes:** Large-range boolean bitmap allocation can be heavy; remote NSS transient errors are mostly tolerated, potentially masking infra issues.

### `sources/base-system/shadow/lib/find_new_sub_gids.c`
- **Purpose:** Allocate subordinate GID ranges (linear or deterministic).
- **Key symbols/config:** `SUB_GID_*`, `SUB_GID_DETERMINISTIC`, `UNSAFE_SUB_GID_DETERMINISTIC_WRAP`.
- **Dependencies/integration:** Uses subordinate DB helpers (`sub_gid_find_free_range`).
- **Risks/study notes:** Unsafe wrap mode explicitly allows overlaps (security risk); deterministic arithmetic overflow checks are critical.

### `sources/base-system/shadow/lib/find_new_sub_uids.c`
- **Purpose:** Allocate subordinate UID ranges (linear or deterministic).
- **Key symbols/config:** `SUB_UID_*`, `SUB_UID_DETERMINISTIC`, `UNSAFE_SUB_UID_DETERMINISTIC_WRAP`.
- **Dependencies/integration:** Uses subordinate DB helpers (`sub_uid_find_free_range`).
- **Risks/study notes:** Same overlap/security caveat as subordinate GIDs in unsafe wrap mode.

### `sources/base-system/shadow/lib/find_new_uid.c`
- **Purpose:** Allocate unused UID in configured ranges.
- **Key symbols/config:** `find_new_uid`, preferred UID handling, system/non-system range logic.
- **Dependencies/integration:** `pwio` scan + NSS check (`prefix_getpwuid`).
- **Risks/study notes:** Similar tradeoffs as GID allocator: memory-size of bitmap, NSS error handling, potential reuse of deleted IDs.

### `sources/base-system/shadow/lib/freezero.c`
- **Purpose:** `freezero(ptr, sz)` implementation (explicit wipe then free).
- **Key symbols/config:** calls `explicit_bzero` then `free`.
- **Dependencies/integration:** Used for password and sensitive buffers where libbsd is absent.
- **Risks/study notes:** Correctness depends on non-optimized-away `explicit_bzero` availability.

### `sources/base-system/shadow/lib/freezero.h`
- **Purpose:** Declaration for `freezero`.
- **Key symbols/config:** `void freezero(void *ptr, size_t size);`
- **Dependencies/integration:** Fallback include when `WITH_LIBBSD` is disabled.
- **Risks/study notes:** Header itself is simple; integration risk is duplicate definitions with platform libs.

### `sources/base-system/shadow/lib/get_pid.c`
- **Purpose:** Parse/obtain pidfd-like handles from CLI input and `/proc`.
- **Key symbols/config:** `get_pidfd_from_fd`, `open_pidfd`.
- **Dependencies/integration:** Uses `get_fd/get_pid`, validates against `/proc/self/uid_map` device identity.
- **Risks/study notes:** Returns negative errno-like values in some paths; caller normalization should be checked.

### `sources/base-system/shadow/lib/getdef.c`
- **Purpose:** Load/query/override `login.defs`-style configuration.
- **Key symbols/config:** `getdef_*`, `putdef_str`, `setdef_config_file`; optional `USE_ECONF` directory-based parser.
- **Dependencies/integration:** Major policy backbone for UID/GID ranges, password rules, login behavior.
- **Risks/study notes:** Unknown key handling differs for “known foreign” vs true unknown; lazy-load global state is process-wide and non-thread-safe.

### `sources/base-system/shadow/lib/getdef.h`
- **Purpose:** Public config accessor declarations.
- **Key symbols/config:** `getdef_bool/num/long/ulong/str`, `putdef_str`, `GETDEF_DEFAULT_UMASK`.
- **Dependencies/integration:** Included by most policy-sensitive modules.
- **Risks/study notes:** Callers must understand defaulting semantics vs hard failures.

### `sources/base-system/shadow/lib/getgr_nam_gid.c`
- **Purpose:** Resolve group by either numeric GID string or name.
- **Key symbols/config:** `getgr_nam_gid`.
- **Dependencies/integration:** Uses parser `get_gid` and deep-copy accessors `xgetgrgid/xgetgrnam`.
- **Risks/study notes:** Ambiguous numeric-looking names resolve as GID first.

### `sources/base-system/shadow/lib/getrange.c`
- **Purpose:** Parse numeric range expressions (`N`, `-N`, `N-`, `N-M`).
- **Key symbols/config:** `getrange`.
- **Dependencies/integration:** Used by command-line options accepting ID/date ranges.
- **Risks/study notes:** Careful min/max constraints via `a2ul`; malformed strings rejected early.

### `sources/base-system/shadow/lib/gettime.c`
- **Purpose:** Time source wrapper supporting reproducible builds via `SOURCE_DATE_EPOCH`.
- **Key symbols/config:** `gettime`.
- **Dependencies/integration:** Uses `shadow_getenv` and robust parse path with fallback to `time(NULL)`.
- **Risks/study notes:** Misconfigured env var logs warning but does not fail.

### `sources/base-system/shadow/lib/groupio.c`
- **Purpose:** Group database adapter on top of `commonio`.
- **Key symbols/config:** `gr_*` APIs, parse/put hooks, `group_open_hook` merge split-group entries, `group_close_hook` split by `MAX_MEMBERS_PER_GROUP`.
- **Dependencies/integration:** Core group add/mod/del operations across tools.
- **Risks/study notes:** Split/merge logic mutates membership arrays and linked list ordering; edge-case testing for duplicate names is important.

### `sources/base-system/shadow/lib/groupio.h`
- **Purpose:** Public group DB manipulation API.
- **Key symbols/config:** `gr_open/lock/update/remove/next/sort` etc.
- **Dependencies/integration:** Used by user/group administration commands.
- **Risks/study notes:** Call-order discipline (lock/open/update/close/unlock) is required for consistency.

### `sources/base-system/shadow/lib/groupmem.c`
- **Purpose:** Deep-copy and free helpers for `struct group`.
- **Key symbols/config:** `__gr_dup`, `gr_free_members`, `gr_free`.
- **Dependencies/integration:** Called by `groupio` hooks and other group-manipulation paths.
- **Risks/study notes:** Frees password with zeroing (`strzero`) when present; partial-allocation cleanup is handled but should be fuzz-tested.

### `sources/base-system/shadow/lib/hushed.c`
- **Purpose:** Determine whether login banners/messages should be suppressed.
- **Key symbols/config:** `hushed`, config `HUSHLOGIN_FILE`.
- **Dependencies/integration:** Uses user passwd entry and either relative-home file check or global hush file lookup.
- **Risks/study notes:** Missing passwd entry or hush file results in noisy login (default false).

### `sources/base-system/shadow/lib/idmapping.c`
- **Purpose:** Parse ID map ranges and write user namespace uid/gid mappings.
- **Key symbols/config:** `get_map_ranges`, `write_mapping`; capability pruning (`capset`), optional `PR_SET_KEEPCAPS`.
- **Dependencies/integration:** Used by `newuidmap/newgidmap`-style tools.
- **Risks/study notes:** Security-critical: capability handling, overflow checks, and exact write format to `uid_map/gid_map` must remain strict.

### `sources/base-system/shadow/lib/idmapping.h`
- **Purpose:** Public types/APIs for namespace mapping support.
- **Key symbols/config:** `struct map_range`, function declarations.
- **Dependencies/integration:** Shared by mapping command implementations.
- **Risks/study notes:** Header guard comment typo (`_ID_MAPPING_H_`) is cosmetic.

### `sources/base-system/shadow/lib/isexpired.c`
- **Purpose:** Determine password/account expiration state.
- **Key symbols/config:** `isexpired` return codes `0..3`; uses shadow fields and `addsl`.
- **Dependencies/integration:** Called by `age.c` and likely login/auth flows.
- **Risks/study notes:** Semantics around `sp_lstchg==0` and passwd marker `"x"` include historical workaround logic.

### `sources/base-system/shadow/lib/limits.c`
- **Purpose:** Non-PAM resource limit and login quota enforcement.
- **Key symbols/config:** `setup_limits`, parser for `/etc/limits` mini-language (`A,C,D,F,...`), `USERGROUPS_ENAB`, `QUOTAS_ENAB`.
- **Dependencies/integration:** Applies `setrlimit`, `setpriority`, `umask`, active session counting.
- **Risks/study notes:** Parser is permissive/legacy; invalid tokens partly ignored with warnings, which may hide policy misconfiguration.

### `sources/base-system/shadow/lib/list.c`
- **Purpose:** Utilities for string-list membership arrays (group member lists).
- **Key symbols/config:** `add_list`, `del_list`, `dup_list`, `free_list`, `is_on_list`, `comma_to_list`.
- **Dependencies/integration:** Heavily used by group membership update logic.
- **Risks/study notes:** Some functions return newly allocated list without freeing old container pointer; caller ownership discipline is required.

### `sources/base-system/shadow/lib/lockpw.c`
- **Purpose:** Fallback implementations of `lckpwdf/ulckpwdf` when libc lacks them.
- **Key symbols/config:** lock retry loops over `pw_lock`/`spw_lock`.
- **Dependencies/integration:** Used by `commonio` lock orchestration on older platforms.
- **Risks/study notes:** Coarse timeout (15s total) and sequential lock order; potential contention behavior under load.

### `sources/base-system/shadow/lib/log.c`
- **Purpose:** Update/read per-UID `lastlog` records on successful login.
- **Key symbols/config:** `dolastlog`.
- **Dependencies/integration:** Uses `_PATH_LASTLOG`, tty/host population.
- **Risks/study notes:** UID-indexed random-access file; sparse/large UID values can stress filesystem space patterns.

### `sources/base-system/shadow/lib/logind.c`
- **Purpose:** systemd-logind integration for session host lookup and active session counts.
- **Key symbols/config:** `get_session_host`, `active_sessions_count`.
- **Dependencies/integration:** `sd-login` APIs; used by login limits/account tools.
- **Risks/study notes:** Only compiled when `ENABLE_LOGIND`; behavior differs from utmp fallback builds.

### `sources/base-system/shadow/lib/loginprompt.c`
- **Purpose:** Interactive login-name prompt with optional issue banner.
- **Key symbols/config:** `login_prompt`, `ISSUE_FILE`, temporary signal handlers for `SIGQUIT/SIGTSTP`.
- **Dependencies/integration:** Pre-auth UX path for `login`-style utilities.
- **Risks/study notes:** Exits on read failures; hostname/login prompt formatting is fixed/localized.

### `sources/base-system/shadow/lib/mail.c`
- **Purpose:** Print mail status hints at login.
- **Key symbols/config:** `mailcheck`, config `MAIL_CHECK_ENAB`, env `MAILDIR`/`MAIL`.
- **Dependencies/integration:** Session startup messaging.
- **Risks/study notes:** Simple atime/mtime heuristic may be inaccurate on noatime/lazytime mounts.

### `sources/base-system/shadow/lib/motd.c`
- **Purpose:** Display message-of-the-day files.
- **Key symbols/config:** `motd`, config `MOTD_FILE` supports colon-separated list.
- **Dependencies/integration:** Login-session informational output.
- **Risks/study notes:** Ignores per-file open failures silently; output errors not strongly surfaced.

### `sources/base-system/shadow/lib/myname.c`
- **Purpose:** Resolve current user passwd entry robustly.
- **Key symbols/config:** `get_my_pwent`.
- **Dependencies/integration:** Uses `getlogin()` with verification against `getuid()`, fallback to `getpwuid`.
- **Risks/study notes:** Shared-UID and utmp corner cases are acknowledged; behavior can differ under `su`.

### `sources/base-system/shadow/lib/nscd.c`
- **Purpose:** Flush nscd caches after account DB modifications.
- **Key symbols/config:** `nscd_flush_cache`, command `/usr/sbin/nscd -i <service>`.
- **Dependencies/integration:** Called by `commonio` when lock count drops to zero and changes occurred.
- **Risks/study notes:** External command execution and exit-code interpretation are platform-sensitive.

### `sources/base-system/shadow/lib/nscd.h`
- **Purpose:** nscd flush API + no-op macro when disabled.
- **Key symbols/config:** `#ifdef USE_NSCD` function vs macro stub.
- **Dependencies/integration:** Lets callers invoke unconditionally.
- **Risks/study notes:** Silent no-op in disabled builds can hide cache consistency assumptions.

### `sources/base-system/shadow/lib/nss.c`
- **Purpose:** Initialize/load subid NSS backend based on `nsswitch.conf`.
- **Key symbols/config:** `nss_init`, `get_subid_nss_handle`, `subid_nss` ops table, atomic init guards.
- **Dependencies/integration:** Dynamically loads `libsubid_<backend>.so`, supplies subordinate ID lookup backend.
- **Risks/study notes:** Busy-wait init synchronization and dynamic loading errors are critical for robustness; only one backend supported.

### `sources/base-system/shadow/lib/obscure.c`
- **Purpose:** Password “obscurity” quality checks (legacy policy layer).
- **Key symbols/config:** `obscure`, `obscure_msg`, `obscure_get_range`; checks palindrome/case-only/similarity/rotation and min/max length.
- **Dependencies/integration:** Uses `login.defs` (`PASS_MIN_LEN`, `PASS_MAX_LEN`, `OBSCURE_CHECKS_ENAB`, `ENCRYPT_METHOD`).
- **Risks/study notes:** Heuristics are old and not entropy-based; avoid assuming modern password-strength guarantees.

### `sources/base-system/shadow/lib/pam_defs.h`
- **Purpose:** PAM include/compatibility glue and default conversation object.
- **Key symbols/config:** `conv` with `SHADOW_PAM_CONVERSATION`; compatibility macros for older PAM constants.
- **Dependencies/integration:** Shared by PAM-enabled authentication/password-change modules.
- **Risks/study notes:** Compile-time macro compatibility is broad; runtime behavior depends on chosen conversation function.

### `sources/base-system/shadow/lib/pam_pass.c`
- **Purpose:** Interactive password change via PAM.
- **Key symbols/config:** `do_pam_passwd(user,silent,change_expired)`, service `"passwd"`, exit code `E_PAM_ERR`.
- **Dependencies/integration:** `pam_start`, `pam_chauthtok`, `pam_end`.
- **Risks/study notes:** Exits process on PAM failures; integration must ensure expected stderr/stdout handling.

### `sources/base-system/shadow/lib/pam_pass_non_interactive.c`
- **Purpose:** Non-interactive PAM password change path with custom conversation.
- **Key symbols/config:** `do_pam_passwd_non_interactive`, static `non_interactive_password`, `ni_conv`.
- **Dependencies/integration:** Used by automation flows needing PAM password update without terminal prompts.
- **Risks/study notes:** Global static password pointer and conversation state are not thread-safe; careful lifetime/zeroing expectations on caller-provided password.

