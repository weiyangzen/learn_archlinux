# nls.c Research

## Purpose
Handles locale initialization/reset and Readline 8-bit/meta behavior defaults, with UTF-8 detection and fallback normalization when `setlocale`/`langinfo` are limited.

## Important Symbols / Config
- Locale state:
  - `_rl_current_locale`
  - `_rl_init_locale`, `_rl_reset_locale`
  - `_rl_init_eightbit`.
- Behavior toggles set here:
  - `_rl_meta_flag`
  - `_rl_convert_meta_chars_to_ascii`
  - `_rl_output_meta_chars`
  - `_rl_utf8locale`.
- Helpers: `_rl_get_locale_var`, `utf8locale`, `find_codeset`, `normalize_codeset` (fallback path).

## Dependencies
- Env access via `sh_get_env_value`.
- Locale APIs (`setlocale`, optional `nl_langinfo(CODESET)`).
- Readline private globals from `rlprivate.h`.

## Integration Role
- Determines whether Readline behaves in byte-only/C locale mode or multibyte/meta-capable mode.
- Provides runtime locale refresh semantics when environment changes.

## Risks
- Locale parsing fallback path is heuristic and may mis-handle unusual locale identifiers.
- Global state mutation affects all subsequent line-editing behavior.

## Study Notes
- If locale is effectively `C`/`POSIX`, module restores conservative ASCII-centric defaults.
