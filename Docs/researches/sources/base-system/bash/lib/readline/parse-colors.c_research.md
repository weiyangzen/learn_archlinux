# Research: sources/base-system/bash/lib/readline/parse-colors.c

## Purpose
Implements Readline color parsing for `LS_COLORS` and populates runtime color tables used by colored completion/stat display.

## Important Symbols / Config
- `get_funky_string(...)`: escape-sequence parser (`\\`, octal, hex, caret escapes) used for `LS_COLORS` token decoding.
- `_rl_color_indicator[]`: default indicator-to-sequence table (`di`, `ln`, `ex`, etc.) under `COLOR_SUPPORT`.
- `free_color_ext_list()`: frees extension-specific linked list (`_rl_color_ext_list`).
- `_rl_parse_colors()`: parses environment variable into indicator table and extension list.
- `rl_reparse_colors()`: reparse only when env value changed.
- Macros/flags: `COLOR_SUPPORT`, `STREQ`, `LEN_STR_PAIR`.

## Dependencies
- Internal headers: `rldefs.h`, `readline.h`, `rlprivate.h`, `rlshell.h`, `parse-colors.h`, `colors.h`.
- Runtime helpers: `sh_get_env_value`, `_rl_errmsg`, `xmalloc`, `savestring`, `free`.

## Integration Role
Called during Readline initialization (when colored completion/stats are enabled) and via explicit reparse. It translates shell-facing color config into internal binary strings consumed by display/completion code.

## Risks
- Parser state machine is permissive and recovery-oriented; malformed input can disable colored features globally.
- Uses shared global buffers (`color_buf`, `_rl_color_ext_list`) and must remain synchronized with lifetime management.
- Error handling recovers on unknown prefixes but may leave partial config applied.

## Study Notes
- The implementation intentionally mirrors GNU `ls`/dircolors parsing behavior.
- Extension entries are prepended, so later definitions override earlier ones.
- `get_funky_string` returns non-NUL-terminated binary payloads by design.
