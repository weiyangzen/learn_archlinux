# Research: sources/base-system/bash/lib/sh/clock.c

## Purpose
Converts `clock_t` values into user-facing minute/second/millisecond format.

## Important symbols/config
- Guarded by `HAVE_TIMES`.
- `clock_t_to_secs(clock_t t, time_t *sp, long *sfp)`:
  - derives seconds + millisecond fraction via `get_clk_tck()`.
- `print_clock_t(FILE *fp, clock_t t)`:
  - prints `"<minutes>m<seconds><decimal><millis>s"`.
  - uses `locale_decpoint()` for locale-aware decimal separator.

## Dependencies
- `get_clk_tck` from `clktck.c`.
- `posixtime.h`, `systimes.h`, stdio.

## Integration role
Supports formatted reporting for shell timing/output paths where raw `clock_t` would be unreadable.

## Risks
- Precision capped to milliseconds; sub-ms discarded.
- Compiled out entirely without `HAVE_TIMES`.

## Study notes
Sanity adjustment ensures fraction never exceeds `999` after scaling.
