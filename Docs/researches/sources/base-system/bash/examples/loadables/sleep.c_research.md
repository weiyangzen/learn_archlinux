# Research: sources/base-system/bash/examples/loadables/sleep.c

## Purpose
Implements a loadable `sleep` builtin supporting fractional seconds and GNU-style interval expressions like `2m30s`.

## Important symbols/config
- `sleep_builtin(WORD_LIST *list)`: validates single non-option argument and sleeps.
- `parse_gnutimefmt()`: parses chained units (`d`, `h`, `m`, `s`) by repeatedly applying `uconvert`.
- Time constants: `S_SEC`, `S_MIN`, `S_HOUR`, `S_DAY`.
- Uses `fsleep(sec, usec)` for final suspension.

## Dependencies
- Bash internals: `loadables.h`, `uconvert`, `fsleep`, `builtin_usage`, `builtin_error`, `QUIT`.
- libc/POSIX time headers and `strchr/strpbrk` for parse heuristics.

## Integration role
Provides in-process sleeping logic with richer interval parsing than a plain integer-only sleep wrapper.

## Risks
- Accepts only one argument; malformed mixed strings fail with generic “bad sleep interval”.
- Potential overflow in long accumulation paths is not deeply guarded.

## Study notes
- If base numeric parsing fails but unit markers appear, code attempts GNU interval parser as fallback.
- Negative inputs are rejected via option/argument check before parse flow.
