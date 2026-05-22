# Research: sources/base-system/bash/lib/intl/printf.c

## Purpose
Implements libintl replacement `printf` family with positional-format support and cross-platform consistency.

## Important Symbols / Config
- Exported wrappers: `libintl_vfprintf/fprintf/vprintf/printf`, `vsprintf/sprintf`, `vsnprintf/snprintf`, `vasprintf/asprintf`, and wide-char variants when enabled.
- Pulls in implementation units directly: `printf-args.c`, `printf-parse.c`, `vasnprintf.c` (and wide-char parse/format variants).
- `USE_REPLACEMENT_CODE_ALWAYS` forces replacement path even without `$` positional markers.
- Handles overflow via `EOVERFLOW` and length checks against `INT_MAX`.

## Dependencies
- Depends on `vasnprintf` core, parser/fetch modules, stdio/wchar APIs, and many platform feature macros.

## Integration Role
Public-facing formatting compatibility layer for gettext/libintl consumers, especially where libc `printf` lacks POSIX positional behavior.

## Risks / Edge Cases
- Translation units are composed by inclusion; compile flags must be consistent.
- Behavior divergence from system `printf` is possible on niche format extensions.
- Wide-char behavior has platform-specific signature differences (`_vsnwprintf` vs `vswprintf`).

## Study Notes
- Central orchestration file; most actual formatting logic lives in included helper units.
