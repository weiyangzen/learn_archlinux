# Research: sources/base-system/bash/examples/loadables/strftime.c

## Purpose
Implements a loadable `strftime` builtin that formats current or specified epoch seconds using `strftime(3)`.

## Important symbols/config
- `strftime_builtin(WORD_LIST *list)`: accepts `format [seconds]`.
- Numeric validation with `valid_number`; rejects negatives/out-of-range casts to `time_t`.
- Dynamic output buffer growth loop (`n=1..8`) using `xrealloc` and repeated `strftime` retries.

## Dependencies
- Bash internals: `builtins.h`, `shell.h`, `common.h`, `bashgetopt.h`, `NOW` macro.
- libc/POSIX: `localtime`, `strftime`, `time_t`, stdio.

## Integration role
Offers shell-side date formatting without external `date` command invocation, using libc formatting directives directly.

## Risks
- Buffer growth is bounded; extremely expansive formats may still truncate to empty output silently (exit remains success).
- Locale/timezone dependence may cause non-portable script expectations.

## Study notes
- Empty format string is treated specially: prints a blank line and succeeds.
