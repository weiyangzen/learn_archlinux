# Research: sources/base-system/sudo/src/regress/ttyname/check_ttyname.c

Source group: `group-008401-cc968b41167d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/src/regress/ttyname/check_ttyname.c`

**Purpose**
- Regression test program for sudo’s tty-name detection path.
- Compares tty derived from sudo/kernel-side logic (`get_process_ttyname`) against libc’s `ttyname(STDIN_FILENO)` when platform support is enabled.
- Also sanity-checks `dev_t` string round-trip via `snprintf` + `sudo_strtonum`.

**Important symbols / configuration**
- `match_ttys(const char *tty1, const char *tty2)`: equality helper.
  - First tries string equality.
  - Falls back to `stat()` + `S_ISCHR` + `st_rdev` comparison (handles alias paths to same character device).
- `get_process_ttyname(char *name, size_t namelen)` (extern): primary sudo-side tty resolver; returns `dev_t` or `NODEV`.
- `main()`:
  - `-v` option enables verbose `OK`/`SKIP` logging.
  - Tracks `ntests` and `errors`; returns `errors` as process exit code.
- Compile-time gating for libc tty check:
  - Enabled when one of multiple platform feature macros is defined (BSD `kinfo_proc*`, `_ttyname_dev`, Solaris `pr_ttydev`, `pstat_getproc`, or `__linux__`).

**Dependencies**
- Standard/POSIX: `stat`, `ttyname`, `getopt`, `snprintf`, `strcmp`, `PATH_MAX`, `LLONG_*`.
- Sudo utility layer:
  - `initprogname`, `getprogname` (program naming/log output).
  - `sudo_strtonum` (validated numeric parsing).
  - `sudo_compat.h`, `sudo_fatal.h`, `sudo_util.h`, `sudo_debug.h`.
- Requires external implementation of `get_process_ttyname` from sudo test/support code.

**Integration role**
- Lives under `regress/ttyname`: test coverage for portability-sensitive tty discovery.
- Validates that sudo’s internal tty lookup is consistent with system libc behavior, or explicitly `SKIP`s when libc cannot provide tty (`ttyname` returns `NULL`).
- Helps catch OS-specific regressions in tty handling and device-number conversion.

**Risks / edge cases**
- `dev_t` round-trip casts through `long long`; on systems where `dev_t` width/encoding differs, mismatch could surface (test is intentionally defensive).
- `ttyname(STDIN_FILENO)` depends on stdin being a tty; non-interactive environments can produce skips or failures.
- Path-based mismatch may still be acceptable if device node aliases exist (handled via `st_rdev`), but inaccessible paths/stat failures can still fail comparison.
- Conditional compilation means behavior differs by platform macro availability; test coverage is not uniform across targets.

**Study notes**
- Distinguish three outcomes: `OK`, `SKIP` (no libc tty), `FAIL`.
- Success-rate line is only printed when `ntests != 0`; full skip suppresses summary.
- Return value equals number of detected errors, making it CI-friendly as a regression test binary.

