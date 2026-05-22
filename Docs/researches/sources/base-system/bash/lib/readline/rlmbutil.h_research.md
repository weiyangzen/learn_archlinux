# Research: sources/base-system/bash/lib/readline/rlmbutil.h

## Purpose
Multibyte/wide-character capability detection and helper API/macros for character navigation, width, and case behavior.

## Important Symbols / Config
- Capability switch: `HANDLE_MULTIBYTE` based on wide-char/locale API probes.
- Fallback wrappers when `mbstate_t` missing.
- Navigation macros: `MB_NEXTCHAR`, `MB_PREVCHAR`; validity helpers `MB_INVALIDCH`, `MB_NULLWCH`.
- Width logic: `_rl_wcwidth`, `WCWIDTH`, combining-char handling (`UNICODE_COMBINING_CHAR`).
- UTF-8 helpers: `UTF8_SINGLEBYTE`, `UTF8_MBFIRSTCHAR`, `UTF8_MBCHAR`.
- Public internals: `_rl_find_prev_mbchar`, `_rl_find_next_mbchar`, `_rl_mbstrlen`, case-compare helpers.

## Dependencies
- Uses `rlstdc.h`; optionally `<wchar.h>`, `<wctype.h>`, `<locale.h>`, `<limits.h>`.

## Integration Role
Used by editing/search/display logic to map byte offsets to character boundaries and visual widths.

## Risks
- Locale/encoding mismatches can produce cursor drift or incorrect selection spans.
- Fallback non-multibyte path forces byte semantics and may change behavior for UTF-8 text.

## Study Notes
- Key for understanding why `rl_point` movement may differ from byte indexing.
