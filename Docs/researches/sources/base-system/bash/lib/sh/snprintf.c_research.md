# Research: sources/base-system/bash/lib/sh/snprintf.c

## Purpose
Large fallback implementation for `snprintf`/`vsnprintf` and `asprintf`/`vasprintf` when libc support is incomplete.

## Important symbols/config
- Enabled under `!HAVE_SNPRINTF || !HAVE_ASPRINTF`.
- Parsing engine:
  - central state struct `DATA` with width/precision/flags/counter/output pointers.
  - `vsnprintf_internal(...)` walks format string and dispatches conversions.
- Supported features include:
  - integer bases and length modifiers (`h`, `hh`, `l`, `ll`, `j`, `z`, `t`, `q`).
  - floating formats (`f/e/g`, plus `%a/%A` via fallback when configured).
  - locale grouping (`'`) using `localeconv` and `groupnum`.
  - wide-char/string conversions when `HANDLE_MULTIBYTE`.
- Dynamic output growth for asprintf mode via `PUT_CHAR` + `PF_ALLOCBUF`.
- Long-double and `%a/%A` can route to `sprintf` fallback helpers (`ldfallback`, `dfallback`).

## Dependencies
- `fmtulong`/`fmtullong`, locale APIs, multibyte APIs, shell allocator wrappers.

## Integration role
Critical portability runtime for formatting across shell and readline on older/quirky libc environments.

## Risks
- Complex, nontrivial formatting logic with many macro paths and historical caveats.
- Commented limitations:
  - no numbered args (`%N$`) or `*M$` width/precision patterns.
  - `%F` long-double fallback quality depends on host `printf`.
- Manual floating conversion routines are approximate and intricate.

## Study notes
This file is effectively a miniature printf library; high-value target for focused tests around flags, locale, and edge numeric values.
