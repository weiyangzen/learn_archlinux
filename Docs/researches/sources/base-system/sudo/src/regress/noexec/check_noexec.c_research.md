# Research: sources/base-system/sudo/src/regress/noexec/check_noexec.c

Source group: `group-008400-d7ccc2d5972c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/src/regress/noexec/check_noexec.c`

### Purpose
Regression test binary for sudo’s `noexec` mechanism. It re-execs itself with execution disabled (via `disable_execute`) and verifies that common execution paths fail as expected.

### Important symbols and configuration
- `main(...)`
  - Parses `-v` for verbose output.
  - Requires one positional arg: either `rexec` or path to `sudo_noexec.so`.
  - If arg is not `rexec`, calls `execve(argv[0], ..., disable_execute(envp, noexec))` to relaunch with noexec environment in effect.
  - Runs test cases and prints success summary.
- `report_status(int status, const char *what)`
  - Normalizes expected failure behavior for `system`/child exec tests.
  - Treats `-1` or exit code `127` as pass; reports failures with exit/signal detail.
- `try_execl()`
  - Forks; child attempts `execl("/bin/true", ...)`; child exits `127` if blocked/fails.
  - Parent waits and evaluates with `report_status`.
- `try_system()`
  - Calls `system("/bin/true > /dev/null 2>&1")`; expects exec failure semantics.
- `try_wordexp()` (guarded by `#ifdef HAVE_WORDEXP_H`)
  - Tests command substitution blocking through `wordexp("$(/bin/echo foo)", ...)`.
  - Accepts multiple platform-specific “blocked/failure” return codes (`-1`, `127`, `WRDE_ERRNO`, `WRDE_SYNTAX`, `WRDE_CMDSUB`, or `0` with empty expansion on HP-UX case).
- Compile-time gates:
  - `HAVE_STDBOOL_H`, `HAVE_WORDEXP_H`, optional `WRDE_ERRNO`.
- Global:
  - `static bool verbose;`

### Dependencies
- System/POSIX: `fork`, `waitpid`, `execl`, `execve`, `system`, `getopt`, `wordexp`, signal/wait macros.
- Sudo internals:
  - `disable_execute(...)` from `<sudo_exec.h>` (core noexec env setup).
  - fatal/logging/program-name helpers from `<sudo_fatal.h>`, `<sudo_util.h>`.
  - portability macros (`FALLTHROUGH`, visibility/attributes via `sudo_dso_public`, `sudo_noreturn`).

### Integration role
Part of `sudo` regression tests under `regress/noexec/`. Validates that noexec interception prevents subprocess execution through multiple libc interfaces (`execl`, `system`, `wordexp` command substitution), including cross-platform return-code variance.

### Risks / edge cases
- Heavy reliance on platform-specific failure conventions; behavior can differ by libc/OS.
- `wordexp` expectations are intentionally broad but still may drift with vendor libc changes.
- Assumes `/bin/true` and `/bin/echo` paths exist.
- `report_status` treats `status == -1` as pass for exec failure context, which is correct for this test intent but coarse.

### Study notes
- The `rexec` sentinel pattern is key: first run sets noexec env, second run performs assertions.
- Expected “pass” is failure to execute commands, not successful command completion.
- `wordexp` branch documents historical quirks (Solaris/FreeBSD/HP-UX), useful when diagnosing portability regressions.

