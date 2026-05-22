# Research: sources/base-system/bash/examples/loadables/strptime.c

## Purpose
Implements a loadable `strptime` builtin that parses date-time strings into epoch seconds, with optional explicit format and a large built-in fallback format list.

## Important symbols/config
- `strptime_builtin(WORD_LIST *list)`: supports `-f format`; otherwise attempts many common formats.
- `date_time_modifiers[]`: keyword shortcuts (`now`, `today`, `tomorrow`, `yesterday`, etc.) mapped to second offsets.
- `date_time_formats[]`: extensive parser format matrix (ISO8601, RFC822/3339-like, US/EU variants, log formats, delimiter-free forms).
- `inittime()`: seeds `struct tm` from local time, then resets to midnight and `tm_isdst=-1`.
- Final conversion via `mktime`; warns if trailing input remains after parse.

## Dependencies
- Bash internals: `bashgetopt.h`, `string_list`, error/warning helpers.
- libc/POSIX: `strptime`, `localtime`, `mktime`, `time_t`.

## Integration role
Provides a script-friendly parser that normalizes many human/system timestamp forms into numeric epoch values inside Bash.

## Risks
- Ambiguous formats may parse unexpectedly depending on locale/libc behavior.
- Uses local timezone/DST rules via `localtime` + `mktime`; results may differ across environments.
- If extra characters remain after parse, command still succeeds (warning only).

## Study notes
- Concatenates all remaining words into one date string (`string_list`), enabling multi-word inputs like `day after tomorrow`.
