# Research: sources/base-system/bash/lib/intl/setlocale.c

## Purpose
Overrides locale-setting behavior so `""` (default locale request) respects user-preferred locale more reliably across macOS/Windows/Cygwin/Android.

## Important Symbols / Config
- Exported APIs: `libintl_setlocale`, and `libintl_newlocale` when `HAVE_NEWLOCALE`.
- Helper mapping/search infrastructure:
  - `category_to_name`, `search`, `setlocale_unixlike`, `setlocale_single`.
  - Large language/country mapping tables for Windows name conversion.
  - macOS fallback heuristics: `get_main_locale_with_same_language`, `get_main_locale_with_same_territory`, CoreFoundation preference extraction.
- Increments `_nl_msg_cat_cntr` after successful locale changes.

## Dependencies
- `gettextP.h` locale helpers (`gl_locale_name_environ`, `gl_locale_name_default`, canonicalization helpers).
- CoreFoundation on macOS paths.
- System `setlocale/newlocale` behavior and numerous platform feature macros.

## Integration Role
Compatibility/stability shim in gettext runtime, ensuring locale selection aligns with environment/user settings and avoids common platform regressions.

## Risks / Edge Cases
- Very platform-branch-heavy; subtle behavior drift is possible when OS locale semantics evolve.
- Windows locale mapping tables are static snapshots and may lag new locale identifiers.
- Fallback heuristics (especially macOS) may pick approximate rather than exact locale.

## Study Notes
- High-value file for cross-platform localization bugs.
- `_nl_msg_cat_cntr` side effect is part of catalog cache invalidation behavior.
