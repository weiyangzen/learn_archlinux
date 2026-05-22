# Research: sources/base-system/bash/lib/sh/mktime.c

## Purpose
Portable `mktime`/`timelocal` implementation with DST and leap-second aware probing logic.

## Important symbols/config
- Exports `mktime(struct tm *tp)` and internal `__mktime_internal(...)` inversion routine.
- Core helper: `ydhms_tm_diff(...)` computes delta between broken-down time tuples.
- Tracks persistent `localtime_offset` hint to reduce probe count.
- Handles:
  - month overflow/underflow normalization.
  - DST disagreement adjustments.
  - optional leap-second adjustments (`LEAP_SECONDS_POSSIBLE`).
  - overflow sanity checks near time_t limits.

## Dependencies
- `localtime`/`localtime_r` behavior, time macros, integer limit macros.

## Integration role
Ensures consistent time conversion on platforms with buggy/incomplete libc `mktime` behavior.

## Risks
- Complex arithmetic and probe logic has high regression surface.
- Assumes wraparound semantics in some paths/comments.

## Study notes
Contributed by Paul Eggert lineage; algorithm is substantially more robust than naive direct normalization.
