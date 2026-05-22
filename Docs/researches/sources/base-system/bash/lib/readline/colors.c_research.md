# Research: sources/base-system/bash/lib/readline/colors.c

## Purpose
Implements filename/prefix color rendering for Readline completion display, adapted from GNU `ls` style color logic.

## Important Symbols / Config
- Built under `COLOR_SUPPORT`.
- Exported functions:
  - `_rl_put_indicator`, `_rl_set_normal_color`
  - `_rl_print_prefix_color`, `_rl_print_color_indicator`
  - `_rl_prep_non_filename_text`
- Global extension list:
  - `COLOR_EXT_TYPE *_rl_color_ext_list`
- Key behavior:
  - Chooses indicator by file stat/lstat type and permission bits (`setuid`, `setgid`, sticky, executable, etc.).
  - Applies extension-specific colors from parsed `LS_COLORS` style entries.
  - Supports custom extension key `readline-colored-completion-prefix`.

## Dependencies
- Headers: `colors.h`, `readline.h`, `rldefs.h`, `posixstat.h`, `xmalloc.h`.
- External data from `parse-colors.c`: `_rl_color_indicator[]`, `_rl_color_ext_list` content.
- Optional hook: `rl_filename_stat_hook` can rewrite filename before stat.

## Integration Role
Provides visual differentiation in completion lists and prefixes, integrated with Readline completion/render paths.

## Risks
- File classification relies on platform `stat` macros; portability differences affect color outcomes.
- Must maintain reset/normal-color sequencing to avoid terminal attribute leakage.
- Hook-modified filename ownership/freeing path must stay correct.

## Study Notes
- Returns boolean-like status indicating whether a color sequence was emitted.
- Missing/dangling symlink and extension precedence are handled explicitly.
