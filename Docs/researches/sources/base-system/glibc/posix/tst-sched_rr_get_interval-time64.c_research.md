# Research: sources/base-system/glibc/posix/tst-sched_rr_get_interval-time64.c

Source group: `group-002550-a41f11af750f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/posix/tst-regex.c`
- **Purpose:** End-to-end regex regression/perf test across multibyte (`UTF-8`) and single-byte (`ISO-8859-1`) locales, including forward and backward search paths.
- **Important symbols/config:** `do_test`, `test_expr`, `run_test`, `run_test_backwards`; optional `--timing`; locale switches (`C.UTF-8`, `de_DE.UTF-8`, `de_DE.ISO-8859-1`); `iconv` conversion of corpus/patterns.
- **Dependencies/integration:** Uses POSIX regex (`regcomp/regexec`) plus GNU regex internals (`re_search`, `re_set_syntax`), glibc test harness (`test-skeleton.c`), locale/iconv runtime data, `tst-regex.input`.
- **Risks/study notes:** Locale availability is a hard dependency; timing paths are CPU-clock dependent; backward path uses GNU internals (not pure POSIX), so behavior differences can surface across backends/architectures.

## `sources/base-system/glibc/posix/tst-regex2.c`
- **Purpose:** Stress test regex engines with patterns containing many optional groups and deep nesting on a large real text (`ChangeLog.14`).
- **Important symbols/config:** `pat[]` stress patterns; four modes (`regexec` with/without `REG_NOSUB`, GNU `re_search` with/without `RE_NO_SUB`); optional partial-file mode (`WHOLE_FILE_TIMING` guard).
- **Dependencies/integration:** Relies on both POSIX and GNU regex APIs, `de_DE.UTF-8` locale, file I/O over glibc source tree artifacts.
- **Risks/study notes:** Sensitive to test data path and locale presence; exercises capture-group indexing correctness and potential catastrophic performance regressions.

## `sources/base-system/glibc/posix/tst-regexloc.c`
- **Purpose:** Locale-sensitive regex range behavior check (`[a-f]*`) under `de_DE.ISO-8859-1`.
- **Important symbols/config:** `regcomp`/`regexec` with expected match span `0..6` on `abcdefCDEF`.
- **Dependencies/integration:** Uses locale collation semantics and glibc regex implementation details.
- **Risks/study notes:** Test documents that behavior in non-POSIX locales is formally unspecified; locks in current glibc-specific ordering expectations.

## `sources/base-system/glibc/posix/tst-rxspencer-no-utf8.c`
- **Purpose:** Variant entrypoint for Spencer regex test logic without extra UTF-8 option handling.
- **Important symbols/config:** Single include of `tst-rxspencer.c`.
- **Dependencies/integration:** Build-system-level variant generation via source inclusion.
- **Risks/study notes:** Behavior entirely inherited from included file; naming indicates matrix coverage split.

## `sources/base-system/glibc/posix/tst-rxspencer.c`
- **Purpose:** Compatibility/behavior suite for regex semantics modeled after rxspencer test vectors.
- **Important symbols/config:** Parsing of tab-separated test file rows; flag mapping to `cflags/eflags`; helpers for syntax rewrites, special-char decoding, UTF-8 substitution (`mb_*` helpers), and match verification.
- **Dependencies/integration:** Uses `regcomp/regexec`, GNU locale behavior, optional `--utf8`; driven by external test data file.
- **Risks/study notes:** Complex parser/flag translation is error-prone; intentionally diverges on some historical rxspencer assumptions (e.g., `REG_EMPTY`); good reference for edge-case regex semantics.

## `sources/base-system/glibc/posix/tst-sched_getaffinity.c`
- **Purpose:** Verify `sched_getaffinity` correctness with oversized dynamic CPU-set buffers.
- **Important symbols/config:** `CPU_ALLOC`, `CPU_ALLOC_SIZE`, `CPU_COUNT_S`; buffer sizes up to `1<<17`.
- **Dependencies/integration:** Scheduler affinity kernel interface + glibc CPU-set macros; support test macros.
- **Risks/study notes:** Explicitly may fail on very large CPU-count systems (>32k CPUs); checks consistency across buffer sizes, not exact mask content.

## `sources/base-system/glibc/posix/tst-sched_rr_get_interval-time64.c`
- **Purpose:** Time64 build variant wrapper for `sched_rr_get_interval` test.
- **Important symbols/config:** Includes `tst-sched_rr_get_interval.c`.
- **Dependencies/integration:** Build-time ABI/time_t coverage.
- **Risks/study notes:** Logic centralized in included source.

## `sources/base-system/glibc/posix/tst-sched_rr_get_interval.c`
- **Purpose:** Validate `sched_rr_get_interval` output and struct bounds.
- **Important symbols/config:** Attempts `sched_setscheduler(..., SCHED_RR, ...)`; checks only first `timespec` entry is written and normalized.
- **Dependencies/integration:** Requires privilege/capability for realtime scheduling; glibc test macros handle unsupported paths.
- **Risks/study notes:** Environment privilege dependent; robustly guards against partial-overwrite bugs.

## `sources/base-system/glibc/posix/tst-spawn-chdir-posix.c`
- **Purpose:** POSIX-alias variant of spawn chdir tests.
- **Important symbols/config:** `#define USE_POSIX_ALIASES` then includes shared implementation.
- **Dependencies/integration:** Switches tested symbols from `_np` to standardized aliases where available.
- **Risks/study notes:** Coverage parity depends on included file paths and macro guards.

## `sources/base-system/glibc/posix/tst-spawn-chdir.c`
- **Purpose:** Functional test for `posix_spawn_file_actions_addchdir_np`/`addfchdir_np` ordering and cwd isolation.
- **Important symbols/config:** `add_chdir`, looped matrix (`spawn/spawnp`, overwrite-path buffer, chdir vs fchdir), file-action sequence tests, `pwd` output verification.
- **Dependencies/integration:** Uses temp-dir helpers, spawn wrappers (`tst-spawn.h`), filesystem semantics, `waitid`.
- **Risks/study notes:** Assumes `pwd` path availability and stable path resolution (`realpath` used to reduce symlink variance); checks path-copy semantics explicitly.

## `sources/base-system/glibc/posix/tst-spawn-static.c`
- **Purpose:** Static/alternate build wrapper for core spawn tests.
- **Important symbols/config:** Includes `tst-spawn.c`.
- **Dependencies/integration:** Reuses same test logic in different link/runtime configuration.
- **Risks/study notes:** No independent logic.

## `sources/base-system/glibc/posix/tst-spawn.c`
- **Purpose:** Core `posix_spawn` file-actions regression test (close/open/dup2/CLOEXEC handling, restart exec path).
- **Important symbols/config:** `--restart` mode, `PREPARE` temp FD setup, `handle_restart` child-side assertions, action list includes `addclose`, `addopen`, `adddup2` (including self-dup to clear CLOEXEC).
- **Dependencies/integration:** Uses glibc support utilities, `tst-spawn.h` abstraction macros, `WAITID`.
- **Risks/study notes:** Relies on descriptor-number discipline; validates subtle CLOEXEC semantics that are easy to regress in spawn internals.

## `sources/base-system/glibc/posix/tst-spawn.h`
- **Purpose:** Macro abstraction layer shared by spawn tests.
- **Important symbols/config:** `PID_T_TYPE`, `POSIX_SPAWN`, `POSIX_SPAWNP`, `WAITID` overridable macros.
- **Dependencies/integration:** Enables reuse across variants (pidfd, compat, static, alias tests).
- **Risks/study notes:** Small but central; macro overrides can silently alter semantics if misconfigured.

## `sources/base-system/glibc/posix/tst-spawn2.c`
- **Purpose:** Negative-path validation for invalid executable paths (`ENOENT`) in `posix_spawn`/`posix_spawnp`.
- **Important symbols/config:** Requires pid to remain unchanged (`-1`), ensures no child creation (`ECHILD`), checks FD leak absence.
- **Dependencies/integration:** Support descriptor snapshot/check API; spawn wrapper macros.
- **Risks/study notes:** Encodes glibc-specific guarantee about not writing pid on failure (POSIX leaves unspecified).

## `sources/base-system/glibc/posix/tst-spawn3.c`
- **Purpose:** Regression for spawn `addopen` behavior under FD exhaustion (`EMFILE` scenarios).
- **Important symbols/config:** Low `RLIMIT_NOFILE`, exhaust open FDs, then spawn shell with redirections and close actions; optional `TST_SPAWN_PIDFD` branch.
- **Dependencies/integration:** Shell execution (`/bin/sh`), temp files, `waitid`.
- **Risks/study notes:** Highly environment/kernel-feature dependent; validates ordering (close-before-open) in child setup.

## `sources/base-system/glibc/posix/tst-spawn4-compat.c`
- **Purpose:** ABI-compat test for old `GLIBC_2_2` `posix_spawn{,p}` ENOEXEC fallback behavior.
- **Important symbols/config:** `compat_symbol_reference`; executable non-shebang script expected to run via shell and exit `65`.
- **Dependencies/integration:** Symbol-versioning framework + process wait checks.
- **Risks/study notes:** Confirms legacy behavior differs from modern default; important for backward-compat contracts.

## `sources/base-system/glibc/posix/tst-spawn4.c`
- **Purpose:** Current-behavior test for ENOEXEC: scripts without shebang should fail.
- **Important symbols/config:** Creates executable text file, expects `POSIX_SPAWN`/`POSIX_SPAWNP` to return `ENOEXEC`.
- **Dependencies/integration:** Contrasts with compat test above to enforce symbol-version split.
- **Risks/study notes:** Useful when auditing behavior changes across symbol versions.

## `sources/base-system/glibc/posix/tst-spawn5.c`
- **Purpose:** Verify spawn/exec signal disposition inheritance and `POSIX_SPAWN_SETSIGDEF` behavior.
- **Important symbols/config:** Restart mode inspects all signal handlers; test cases for default handlers, custom handlers, ignored signals, and explicit reset via spawn attrs.
- **Dependencies/integration:** `sigaction`, spawn attrs, `WAITID`.
- **Risks/study notes:** Internal/non-standard signals are skipped by design; broad loop over signals catches subtle initialization regressions.

## `sources/base-system/glibc/posix/tst-spawn6.c`
- **Purpose:** Test `posix_spawn_file_actions_addtcsetpgrp_np` controlling-terminal extension.
- **Important symbols/config:** Child session/PTY setup, restart verifier checks `tcgetpgrp`; combinations with `POSIX_SPAWN_SETPGROUP`, `addclose`, `POSIX_SPAWN_SETSID` (expected `ENOTTY`).
- **Dependencies/integration:** PTY APIs (`posix_openpt`, `grantpt`, `unlockpt`, `ptsname_r`), ioctl `TIOCSCTTY`, spawn attrs/actions.
- **Risks/study notes:** Terminal availability and kernel behavior can gate execution; strong coverage of action ordering and error propagation.

## `sources/base-system/glibc/posix/tst-spawn7.c`
- **Purpose:** Additional spawn signal-handling checks focusing on inherited `SIG_IGN` vs default semantics.
- **Important symbols/config:** Restart mode validates per-signal handlers; `spawn_signal_test`, `do_test_signals`, optional `POSIX_SPAWN_SETSIGDEF`.
- **Dependencies/integration:** `sigaction`, spawn wrappers, `WAITID`.
- **Risks/study notes:** Assumes non-internal signals are queryable; catches regressions in disposition reset rules across `exec` boundary.

## `sources/base-system/glibc/posix/tst-sysconf-empty-chroot.c`
- **Purpose:** Ensure `sysconf(_SC_NPROCESSORS_ONLN)` still works in empty chroot.
- **Important symbols/config:** SMP precheck in isolated subprocess, root/chroot capability checks, chrooted callback verifying CPU count >0 and !=1.
- **Dependencies/integration:** glibc support namespace/chroot helpers, subprocess isolation.
- **Risks/study notes:** Requires root and chroot support; skips on uniprocessor or unsupported environments.

## `sources/base-system/glibc/posix/tst-sysconf.c`
- **Purpose:** Validate consistency between compile-time POSIX option macros and runtime `sysconf`.
- **Important symbols/config:** `posix_options[]` table linking `_POSIX*` / `_POSIX2*` to `_SC*`; checks zero/positive/standard-version (`200809L`) expectations.
- **Dependencies/integration:** Central conformance check tied to `unistd.h` feature macro definitions.
- **Risks/study notes:** Sensitive to standards interpretation and conditional macro availability.

## `sources/base-system/glibc/posix/tst-truncate-common.c`
- **Purpose:** Shared truncation test logic for `truncate`/`ftruncate` and large-offset variants.
- **Important symbols/config:** `do_test_with_offset`, temp file creation in `PREPARE`, verifies shrink and grow paths after `pwrite`.
- **Dependencies/integration:** Used by both 32-bit and 64-bit offset tests.
- **Risks/study notes:** Growth tests exceed strict POSIX minimums (explicitly acknowledged), so aimed at Unix behavior.

## `sources/base-system/glibc/posix/tst-truncate.c`
- **Purpose:** Baseline truncate test using offset `0`.
- **Important symbols/config:** Includes shared file and delegates to `do_test_with_offset(0)`.
- **Dependencies/integration:** Wrapper for common logic.
- **Risks/study notes:** Minimal; inherits all behavior from common module.

## `sources/base-system/glibc/posix/tst-truncate64.c`
- **Purpose:** Large-file truncate coverage with `_FILE_OFFSET_BITS 64`.
- **Important symbols/config:** Runs common test at `0` and at `UINT32_MAX + 512`.
- **Dependencies/integration:** Validates 64-bit off_t path and large-offset handling.
- **Risks/study notes:** Exposes filesystem/kernel large-file support issues quickly.

## `sources/base-system/glibc/posix/tst-vfork1.c`
- **Purpose:** Basic `vfork` correctness test around `getpid` behavior and parent/child PID consistency.
- **Important symbols/config:** Two `vfork` rounds; child writes its pid through pipe; parent compares `p0..p5`.
- **Dependencies/integration:** Uses non-POSIX-safe-in-vfork functions intentionally (`getpid`, `write`) as implementation regression checks.
- **Risks/study notes:** Behavior is implementation-focused rather than strict standard portability.

## `sources/base-system/glibc/posix/tst-vfork2.c`
- **Purpose:** `vfork` test under signal/timer pressure (SIGALRM handler raises SIGUSR1).
- **Important symbols/config:** Periodic timer during first `vfork` child sleep, checks for `raise` failures and PID invariants.
- **Dependencies/integration:** Signals, `setitimer`, `nanosleep`, pipe/wait coordination.
- **Risks/study notes:** Timing-sensitive; designed to catch signal-state corruption around `vfork`.

## `sources/base-system/glibc/posix/tst-vfork3.c`
- **Purpose:** Validate `vfork` + `execvp/execlp` script execution paths, including shebang and non-shebang behavior.
- **Important symbols/config:** Temporary script directory prep, repeated `run_script` loops, PATH manipulation, child exits with errno on exec failure.
- **Dependencies/integration:** Filesystem/script execution semantics, environment handling.
- **Risks/study notes:** Depends on `/bin/sh` and shell script behavior; useful for exec fallback compatibility checks.

## `sources/base-system/glibc/posix/tst-wait-skeleton.c`
- **Purpose:** Shared behavioral test framework for `wait3`/`wait4` semantics.
- **Important symbols/config:** `WAIT_CALL` macro hook; child transitions (`SIGSTOP`, `SIGCONT`, `SIGKILL`); SIGCHLD verification via `sigwaitinfo`; optional `WCONTINUED`.
- **Dependencies/integration:** `support_process_state` synchronization avoids race conditions; reused by wrapper tests.
- **Risks/study notes:** Platform differences (`WCONTINUED`, `ENOTSUP`) handled conditionally; race-sensitive area carefully synchronized.

## `sources/base-system/glibc/posix/tst-wait3-time64.c`
- **Purpose:** Time64 variant wrapper for wait3 tests.
- **Important symbols/config:** Includes `tst-wait3.c`.
- **Dependencies/integration:** ABI coverage only.
- **Risks/study notes:** No standalone logic.

## `sources/base-system/glibc/posix/tst-wait3.c`
- **Purpose:** Execute wait-skeleton against `wait3`.
- **Important symbols/config:** `WAIT_CALL` maps to `wait3(...)`, then includes skeleton.
- **Dependencies/integration:** Ensures API-level conformance through shared scenario set.
- **Risks/study notes:** Depends on wait3 availability/semantics in target sysdeps.

## `sources/base-system/glibc/posix/tst-wait4-time64.c`
- **Purpose:** Time64 variant wrapper for wait4 tests.
- **Important symbols/config:** Includes `tst-wait4.c`.
- **Dependencies/integration:** ABI/time_t coverage.
- **Risks/study notes:** Inherits behavior from included file.

## `sources/base-system/glibc/posix/tst-wait4.c`
- **Purpose:** Execute wait-skeleton against `wait4(pid,...)`.
- **Important symbols/config:** `WAIT_CALL` maps to `wait4`.
- **Dependencies/integration:** Shares full stop/continue/kill scenario coverage via skeleton.
- **Risks/study notes:** Directly exposes wait4 backend stub/implementation mismatches.

## `sources/base-system/glibc/posix/tst-waitid.c`
- **Purpose:** Comprehensive `waitid` behavior test for `P_PID`, `P_PGID`, and `P_ALL`.
- **Important symbols/config:** `do_test_waitd_common`; validates `WSTOPPED`, `WCONTINUED`, `WNOWAIT`, `WNOHANG`, SIGCHLD metadata consistency.
- **Dependencies/integration:** `support_process_state`, signal blocking + `sigwaitinfo`, process-group setup.
- **Risks/study notes:** Covers many race-prone transitions; optional feature branches handle platform support gaps.

## `sources/base-system/glibc/posix/tst-wordexp-nocmd.c`
- **Purpose:** Security regression test: `WRDE_NOCMD` must block command execution.
- **Important symbols/config:** Optional PID-namespace fork-count oracle (`next_pid`), `expect_failure`, arithmetic-overflow cases, CVE-2014-7817-style command-substitution probes.
- **Dependencies/integration:** Namespace/chroot support helpers, `wordexp`.
- **Risks/study notes:** Reduced coverage if `CLONE_NEWPID` unavailable; still verifies error-code behavior.

## `sources/base-system/glibc/posix/tst-wordexp-reuse.c`
- **Purpose:** Validate `wordexp` behavior with `WRDE_REUSE` combinations (`WRDE_DOOFFS`, `WRDE_APPEND`).
- **Important symbols/config:** Multiple scoped test blocks, `mtrace`, checks for replacement vs append semantics.
- **Dependencies/integration:** `wordexp` memory lifecycle (`wordfree`) and flag interaction checks.
- **Risks/study notes:** Ensures flags do not produce stale/concatenated state unexpectedly.

## `sources/base-system/glibc/posix/tstgetopt.c`
- **Purpose:** CLI parser behavior test for `getopt_long`, short+long options, aliases, optional/required args.
- **Important symbols/config:** Option table includes `--color/--colour` alias; verifies parsed state and remaining non-option arg (`random`).
- **Dependencies/integration:** Standalone executable, no test-driver harness.
- **Risks/study notes:** Asserts exact argument behavior; useful for compatibility with GNU getopt semantics.

## `sources/base-system/glibc/posix/uname-values.h`
- **Purpose:** Indirection header for compile-time `uname` constant strings (`UNAME_*` macros).
- **Important symbols/config:** Requires sysdeps or generated `config-name.h` to define `UNAME_SYSNAME/RELEASE/VERSION/MACHINE`.
- **Dependencies/integration:** Consumed by generic `uname.c`; allows per-architecture overrides.
- **Risks/study notes:** Missing/incorrect macro definitions would break build or produce wrong uts fields.

## `sources/base-system/glibc/posix/uname.c`
- **Purpose:** Generic `uname` implementation.
- **Important symbols/config:** `__uname` validates pointer, calls `__gethostname` for `nodename`, fills static fields from `UNAME_*`, exports `uname` weak alias.
- **Dependencies/integration:** Integrates runtime hostname with build-time platform strings; errno preservation around tolerated hostname errors.
- **Risks/study notes:** Uses `strncpy` into fixed-size `utsname` fields (intentional truncation semantics); behavior depends on sysdeps for hostname syscall path.

## `sources/base-system/glibc/posix/unistd.h`
- **Purpose:** Primary POSIX/GNU API declaration header for process, file, environment, and system configuration interfaces.
- **Important symbols/config:** Feature-test-macro-driven constants (`_POSIX_VERSION`, `_XOPEN_VERSION` etc.), type typedef gates, large-file redirections (`*64`), function declarations, extension blocks (`__USE_GNU`, `__USE_MISC`, etc.).
- **Dependencies/integration:** Central ABI contract across libc; includes many bits headers (`posix_opt`, `confname`, `unistd_ext`, fortify overlays).
- **Risks/study notes:** Any macro/guard mistake can cause ABI/API visibility regressions; cancellation-point annotations and redirect macros are critical for correctness/toolchain compatibility.

## `sources/base-system/glibc/posix/vfork.c`
- **Purpose:** Generic fallback `vfork` implementation.
- **Important symbols/config:** `__vfork` simply calls `__fork`; weak alias to `vfork`.
- **Dependencies/integration:** Used on targets lacking specialized `vfork` sysdeps implementation.
- **Risks/study notes:** Semantic/performance differences vs real `vfork`; acceptable as fallback but can affect tests relying on strict `vfork` behavior.

## `sources/base-system/glibc/posix/wait.c`
- **Purpose:** Generic `wait` wrapper.
- **Important symbols/config:** `__wait` delegates to `__waitpid(WAIT_ANY, ...)`; weak alias exported.
- **Dependencies/integration:** Minimal adapter layered over `waitpid`.
- **Risks/study notes:** Behavior quality entirely depends on underlying `waitpid`/`wait4` implementation.

## `sources/base-system/glibc/posix/wait.h`
- **Purpose:** Compatibility forwarding header.
- **Important symbols/config:** Includes `<sys/wait.h>` only.
- **Dependencies/integration:** Maintains historical include path compatibility.
- **Risks/study notes:** No logic; low risk.

## `sources/base-system/glibc/posix/wait3.c`
- **Purpose:** Generic `wait3` wrapper implementation.
- **Important symbols/config:** `__wait3` delegates to `__wait4(WAIT_ANY, ...)`; weak alias.
- **Dependencies/integration:** Requires functional `__wait4` sysdeps override for real support.
- **Risks/study notes:** On platforms with `wait4` stub, this effectively inherits `ENOSYS`.

## `sources/base-system/glibc/posix/wait4.c`
- **Purpose:** Stub fallback for `wait4` when platform implementation is missing.
- **Important symbols/config:** Always sets `errno=ENOSYS` and returns `-1`; `stub_warning(wait4)`.
- **Dependencies/integration:** Expected to be replaced by sysdeps on supported targets.
- **Risks/study notes:** Critical to interpret tests vs target sysdeps selection; presence of stub implies unsupported feature path.

## `sources/base-system/glibc/posix/waitid.c`
- **Purpose:** Stub fallback for `waitid`.
- **Important symbols/config:** `__waitid` returns `-1` with `ENOSYS`; weak alias.
- **Dependencies/integration:** Replaced by target-specific implementation where available.
- **Risks/study notes:** Tests must account for ENOSYS paths on unsupported platforms.

## `sources/base-system/glibc/posix/waitpid.c`
- **Purpose:** Generic `waitpid` implementation via `__wait4`.
- **Important symbols/config:** `__waitpid(pid,stat,options)` delegates to `__wait4(pid,...,NULL)`; hidden+weak aliases.
- **Dependencies/integration:** Core wait behavior funnels through wait4 backend.
- **Risks/study notes:** If `wait4` is stubbed, `waitpid` also fails; sysdeps override is essential.

## `sources/base-system/glibc/posix/wordexp-test.c`
- **Purpose:** Large conformance/regression suite for `wordexp` parsing, expansion, splitting, flags, and error handling.
- **Important symbols/config:** `test_case[]` matrix; `testit` harness with environment/IFS control; page-boundary input allocation (`support_next_to_fault`) to catch overreads; glob/tilde setup.
- **Dependencies/integration:** Relies on shell-like expansion semantics, temp filesystem sandbox, passwd DB for `~user` checks.
- **Risks/study notes:** Very broad behavioral oracle; can fail due to environment/shell differences if assumptions drift; excellent source for edge-case semantics.

## `sources/base-system/glibc/posix/wordexp-tst.sh`
- **Purpose:** Scripted supplemental `wordexp` checks focused on positional parameter expansions (`$*`, `$@`, `$#`, `${11}`, quoting behavior).
- **Important symbols/config:** Runs `wordexp-test` with crafted argv/env and compares exact output via `cmp`; manipulates `IFS`.
- **Dependencies/integration:** Part of build/test harness using `common_objpfx` and launcher prefixes.
- **Risks/study notes:** Output-string exactness makes it brittle to formatting changes; comments note intentional bash-compat behaviors.

