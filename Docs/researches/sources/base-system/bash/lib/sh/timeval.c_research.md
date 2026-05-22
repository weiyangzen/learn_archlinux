# File Research: sources/base-system/bash/lib/sh/timeval.c

## Purpose
Utilities for arithmetic and formatting on `struct timeval` values.

## Important Symbols/Config
- Arithmetic: `difftimeval`, `addtimeval`, `multimeval`, `divtimeval`
- Metrics/formatting: `timeval_to_cpu`, `timeval_to_secs`, `print_timeval`
- Compiled with `HAVE_TIMEVAL`

## Dependencies
- `locale_decpoint()` for localized decimal separator
- Standard timeval/time types

## Integration Role
Used by shell timing/reporting logic to compute durations and display-friendly values.

## Risks
- `timeval_to_cpu` is labeled barely tested in-source; edge precision behavior should be validated before reuse changes.

## Study Notes
`timeval_to_secs` includes rounding behavior controlled by `maxval`; check this before changing output format expectations.
