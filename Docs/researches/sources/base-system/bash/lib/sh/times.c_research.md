# File Research: sources/base-system/bash/lib/sh/times.c

## Purpose
Fallback implementation of `times(3)` for platforms lacking native support.

## Important Symbols/Config
- `times(struct tms *tms)` under `!HAVE_TIMES`
- `CONVTCK` conversion macro using cached `clk_tck`

## Dependencies
- `get_clk_tck`, optional `getrusage`, `gettimeofday`, `time`
- `struct tms` from `systimes.h`

## Integration Role
Ensures shell timing statistics remain available across older/minimal systems.

## Risks
- Fallback without `getrusage` provides coarse data (zeros for CPU fields).

## Study Notes
Behavior quality strongly depends on platform capabilities detected at build time.
