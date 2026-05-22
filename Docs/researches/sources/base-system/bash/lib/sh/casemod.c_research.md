# Research: sources/base-system/bash/lib/sh/casemod.c

## Purpose
Implements case transformation engine for shell string operations, including pattern-scoped and word-scoped behavior.

## Important symbols/config
- Flag constants (must align with `externs.h`):
  - `CASE_LOWER`, `CASE_UPPER`, `CASE_CAPITALIZE`, `CASE_UNCAP`, `CASE_TOGGLE`, `CASE_TOGGLEALL`, `CASE_UPFIRST`, `CASE_LOWFIRST`, `CASE_USEWORDS`.
- Main API: `sh_modcase(const char *string, char *pat, int flags)`.
- Pattern filter: `strmatch(..., FNM_EXTMATCH)` on per-character slices when `pat` provided.
- Multibyte path (`HANDLE_MULTIBYTE`):
  - uses `mbrtowc`, `wcrtomb`, wide case transforms, `ADVANCE_CHAR`.

## Dependencies
- Multibyte utilities: `shmbchar.h`, `shmbutil.h`.
- Locale/case helpers: `ctype`, `isw*`, `tow*`.
- Bash helpers: `substring`, `xmalloc`.

## Integration role
Backs parameter expansion case-modification features and related shell transformations where locale-correct behavior matters.

## Risks
- Output buffer heuristic `xmalloc(2*end + 1)` can be tight under locale expansions that widen characters.
- Complex flag interactions (e.g., `CASE_USEWORDS` + selective pattern) are hard to reason about and regression-prone.
- Invalid multibyte sequences degrade to bytewise behavior.

## Study notes
Not just global case conversion: supports first-letter and word-sensitive modes with optional selective matching.
