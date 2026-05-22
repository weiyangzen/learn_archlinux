# Research: sources/base-system/bash/lib/sh/fmtumax.c

## Purpose
`uintmax_t` formatter variant generated from `fmtulong.c`.

## Important symbols/config
- Macro remapping:
  - `LONG -> intmax_t`
  - `UNSIGNED_LONG -> uintmax_t`
  - `fmtulong -> fmtumax`

## Dependencies
- Shared conversion logic from `fmtulong.c`.

## Integration role
Provides widest-portable integer formatting used by generic numeric helpers (`itos.c`).

## Risks
- Inherits buffer-size caveats from `fmtulong.c`.

## Study notes
Tiny file; behavior entirely delegated to shared template source.
