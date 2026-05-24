# Research: sources/base-system/sudo/plugins/sudoers/regress/starttime/check_starttime.c

Source group: `group-008377-1de5e027d7ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/sudo/plugins/sudoers/regress/starttime/check_starttime.c](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/regress/starttime/check_starttime.c)

### Purpose
Regression test for `get_starttime()` in sudo’s timestamp/starttime support. It checks start-time retrieval for current process and parent process, and validates that the current process start time is close to “now” (with tolerance).

### Important symbols and configuration
- `#if defined(sudo_kinfo_proc) || defined(__linux__) || defined(HAVE_STRUCT_PSINFO_PR_TTYDEV) || defined(HAVE_PSTAT_GETPROC) || defined(__gnu_hurd__)`
  - Gates whether starttime testing is supported on this platform.
  - If not supported, `main()` returns `0` (test effectively skipped).
- `get_now(struct timespec *now)`
  - Linux: reads `/proc/stat`, parses `btime`, then converts real time to boot-relative time (`now->tv_sec -= btime`), matching Linux process start-time basis.
  - Non-Linux supported platforms: uses wall-clock time via `sudo_gettime_real`.
- `main(...)`
  - Parses `-v` (ignored).
  - Gets `now`, then tests `get_starttime()` for `getpid()` and `getppid()`.
  - Validates self start time within ±30 seconds (`sudo_timespecsub(&then, &now, &delta)`).
  - Adjusts for CI faketime via `FAKETIME` env parsed as numeric offset.
  - Prints test summary and returns `errors` count.

### Dependencies
- Sudo internal APIs:
  - `get_starttime()` from `<timestamp.h>`
  - `sudo_gettime_real`, `sudo_timespecsub`, `sudo_strtonum` from sudo util libs
  - `initprogname`, `getprogname`, `sudo_fatal_nodebug`
- System interfaces:
  - `/proc/stat` format (`btime`) on Linux
  - process IDs via `getpid()` / `getppid()`

### Integration role
- Lives under sudoers regression tests and validates platform-specific plumbing used by timestamp/session logic that relies on stable process start-time identity.
- Especially relevant for Linux where start time is boot-relative, and for CI environments using time-mocking.

### Risks / edge cases
- In Linux `get_now()`, early `return -1` on parse/time failure can bypass `fclose(fp)` (small fd-leak risk during failure path).
- Assumes `/proc/stat` has parseable `btime`; unusual container/proc environments could fail.
- `FAKETIME` parsing passes `NULL` for error string, so malformed values may not be surfaced clearly.
- ±30s tolerance is broad enough for drift but may hide subtle timing regressions.

### Study notes
- Compare with actual `get_starttime()` implementations per platform to confirm clock basis assumptions.
- Review adjacent regress tests in `regress/starttime/` for coverage gaps (e.g., failure-path assertions, tighter timing checks).
- If investigating CI flakes, inspect `FAKETIME` handling and `/proc/stat` availability first.

