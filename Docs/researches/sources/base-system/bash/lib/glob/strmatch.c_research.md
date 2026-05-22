# Research: sources/base-system/bash/lib/glob/strmatch.c

## Purpose
`strmatch.c` is a thin public wrapper layer exposing `strmatch` (and `wcsmatch` when multibyte is enabled), delegating actual work to internal engines.

## Important symbols/config
- `strmatch(char *pattern, char *string, int flags)`:
- Validates non-null arguments.
- Returns `FNM_NOMATCH` on null input.
- Delegates to `xstrmatch`.
- `wcsmatch(wchar_t *wpattern, wchar_t *wstring, int flags)` (conditional): delegates to `internal_wstrmatch`.

## Dependencies
- Declares externs for `xstrmatch` and `internal_wstrmatch` implemented elsewhere (`smatch.c` generated code).
- Includes `strmatch.h` for flag and return-value contracts.

## Integration role
- Stable call boundary used by globbing and shell matching callers.
- Keeps interface small while allowing internal implementation complexity to evolve.

## Risks
- Minimal logic here; main risk is ABI/contract mismatch if internals change signatures/semantics.
- Wrapper-level null checks may mask upstream misuse patterns during debugging.

## Study notes
- This file is intentionally simple; semantic behavior lives in `smatch.c`/`sm_loop.c`.
- Test scaffold (`#ifdef TEST`) is useful for isolated matcher sanity checks.
