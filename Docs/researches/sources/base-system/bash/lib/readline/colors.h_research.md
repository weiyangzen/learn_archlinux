# Research: sources/base-system/bash/lib/readline/colors.h

## Purpose
Declares data types, enums, globals, and function prototypes for Readline colorized completion support.

## Important Symbols / Config
- Types:
  - `struct bin_str` for possibly-NUL-containing indicator strings.
  - `COLOR_EXT_TYPE` linked list for extension-based indicators.
- Globals:
  - `extern struct bin_str _rl_color_indicator[]`
  - `extern COLOR_EXT_TYPE *_rl_color_ext_list`
- Enums:
  - `enum indicator_no` (color slots like `C_DIR`, `C_EXEC`, `C_MISSING`, etc.)
  - `enum filetype` classification values.
- Macro mapping:
  - `FILETYPE_INDICATORS` maps `filetype` to color indicator classes.
  - `C_PREFIX` default prefix indicator alias.
- APIs:
  - `_rl_put_indicator`, `_rl_set_normal_color`, `_rl_print_prefix_color`, `_rl_print_color_indicator`, `_rl_prep_non_filename_text`.

## Dependencies
- Uses `size_t` from `<stdio.h>`.
- Optional `stdbool.h` path, with fallback bool typedef/macro.
- Relies on filesystem mode macros (`S_IXUGO` fallback provided).

## Integration Role
Acts as interface contract between parser/config code (`parse-colors.c`) and renderer (`colors.c`) and completion display logic.

## Risks
- Any enum ordering changes can break index-based assumptions in default indicator tables.
- Fallback bool definitions may conflict if included in unusual compile environments.

## Study Notes
- Design explicitly supports binary-safe indicator strings, not plain C strings.
- Header provenance is GNU coreutils color logic adapted for Readline.
