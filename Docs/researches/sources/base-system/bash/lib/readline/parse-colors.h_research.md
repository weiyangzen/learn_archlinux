# Research: sources/base-system/bash/lib/readline/parse-colors.h

## Purpose
Declares color parsing entrypoints and shared constants/tables for `LS_COLORS` handling in Readline.

## Important Symbols / Config
- `_rl_parse_colors(void)`: parser entrypoint.
- `indicator_name[]`: canonical 2-char indicator keys (`lc`, `rc`, `di`, `ex`, `cl`, etc.).
- `color_buf`: shared backing buffer for parsed sequence storage.
- `LEN_STR_PAIR(s)`: helper for `{len,string}` initializer pairs.

## Dependencies
- Includes `readline.h` for base library types.
- Consumed by `parse-colors.c` and color-aware completion/display code.

## Integration Role
Acts as contract between parser implementation and users of parsed color indicators/extensions.

## Risks
- Header-level `static` declarations (`indicator_name`, `color_buf`) imply translation-unit-local copies; maintainers must ensure intended visibility/ownership model.
- Tight coupling with `colors.h` indicator ordering; index drift would corrupt mappings.

## Study Notes
- Indicator order is semantically significant because parse logic maps text keys to array indexes.
