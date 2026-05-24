# Research: sources/base-system/sudo/lib/util/regress/strsig/strsig_test.c

Source group: `group-008296-56d025016c7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/util/regress/strsig/strsig_test.c`

### Purpose
Regression test for sudo’s signal name/number conversion helpers:
- `sudo_sig2str(int, char*)` (number -> short signal name)
- `sudo_str2sig(const char*, int*)` (name -> number)

It validates expected behavior across many platform-dependent signals, aliases, real-time signals, and invalid input.

### Important Symbols / Configuration
- `struct signal_data signal_data[]`: canonical test vector table.
  - Fields: expected return (`rval`), signal number (`signo`), primary name (`sigstr`), optional alias (`altstr`).
  - Includes platform-guarded entries (`#ifdef SIG...`) and one invalid case `{ -1, 1024, "QWERT", NULL }`.
- `test_sig2str()`:
  - Compiled only when `!HAVE_SIG2STR`.
  - Confirms return code and output string (accepts alias via `altstr`).
- `test_str2sig()`:
  - Compiled only when `!HAVE_STR2SIG`.
  - Confirms return code and parsed signal number.
- `init_sigrt()`:
  - When `SIGRTMIN/SIGRTMAX` exist, fills placeholder entries (`signo == -1`) with runtime real-time signal values.
- `main()`:
  - Initializes program name/logging helpers.
  - Accepts `-v` but intentionally ignores it.
  - Runs both tests, prints summary, returns error count as process exit code.

### Dependencies
- Standard headers: `signal.h`, `string.h`, `unistd.h`, etc.
- Sudo utility layer:
  - `sudo_compat.h`, `sudo_util.h`, `sudo_fatal.h`
  - `initprogname()`, `getprogname()`, `sudo_warnx_nodebug()`
  - conversion functions under test (`sudo_sig2str`, `sudo_str2sig`)

### Integration Role
- Part of sudo’s `lib/util/regress` suite.
- Guards cross-platform correctness of signal conversion fallbacks/wrappers where libc behavior or API availability differs.
- Exit status is directly usable by automated test harnesses/CI.

### Risks / Edge Cases
- Heavy platform variance: missing/aliased signals are handled, but coverage differs by OS due to `#ifdef`s.
- Real-time signal assumptions: tests fixed offsets (`RTMIN+N`, `RTMAX-N`); depends on valid runtime ranges.
- Conditional compilation means some logic is skipped entirely when system APIs are present (`HAVE_SIG2STR`/`HAVE_STR2SIG`), reducing fallback-path coverage on such builds.
- Invalid-input testing is minimal (single malformed token, one large signal number).

### Study Notes
- This file is a good map of signal-name portability quirks (`ABRT/IOT`, `CHLD/CLD`, `IO/POLL`, FreeBSD `SIGLWP` caveat).
- Sentinel design is important:
  - `signo == 0` ends `test_sig2str` loop.
  - `sigstr == NULL` ends `test_str2sig` loop.
- Failure reporting is intentionally human-readable and names the failing signal token for fast diagnosis.

