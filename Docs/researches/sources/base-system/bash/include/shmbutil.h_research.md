# Research: sources/base-system/bash/include/shmbutil.h

## Purpose
Large multibyte utility/macro layer for character iteration, copying, and escaped-fragment construction, with single-byte fallbacks when multibyte support is disabled.

## Important Symbols / Config
- Include guard: `_SH_MBUTIL_H_`.
- Includes `stdc.h`, `config.h`, and `shmbchar.h` when `HANDLE_MULTIBYTE`.
- Exported functions/vars:
  - `xwcsrtombs`, `xmbsrtowcs`, `xdupmbstowcs`, `mbstrlen`, `xstrchr`
  - globals: `locale_mb_cur_max`, `locale_utf8locale`
- Validation/length helpers: `MB_INVALIDCH`, `MB_NULLWCH`, `MB_STRLEN`, `MBLEN`, `MBRLEN`, UTF-8 classification macros.
- State helpers: `DECLARE_MBSTATE`, `INITIALIZE_MBSTATE`.
- Iteration/copy macros:
  - `ADVANCE_CHAR`, `ADVANCE_CHAR_P`, `BACKUP_CHAR`, `BACKUP_CHAR_P`
  - `COPY_CHAR_P`, `COPY_CHAR_I`
- Substitution-context macros with control-flow assumptions/goto usage:
  - `SCOPY_CHAR_I`, `SCOPY_CHAR_M`, `SADD_MBCHAR`, `SADD_MBQCHAR_BODY`, `SADD_MBCHAR_BODY`
- Inline helper: `mbcharlen(char *s, size_t maxlen)`.

## Dependencies
- Multibyte libc APIs: `mbrlen`, `mbstate_t`, `MB_CUR_MAX`.
- Assumes surrounding context provides symbols like `xmalloc`, `FASTCOPY`, `CTLESC`, `temp`, label `add_string` (for some macros).

## Integration Role
Critical plumbing for safe-ish traversal of possibly invalid/incomplete multibyte sequences in parser and expansion code paths.

## Risks
- Extremely macro-heavy with hidden control flow (`goto`, temporary symbol requirements), making misuse easy.
- Some macros rely on predeclared `state`; caller contract is strict.
- Invalid multibyte sequences are often coerced to 1-byte advance, potentially masking upstream data issues.

## Study Notes
- Header explicitly states part of macro set is only safe in `subst.c` contexts.
- Balances correctness and resilience by restoring `mbstate_t` on invalid sequence detection.
