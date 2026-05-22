# Research: sources/base-system/bash/lib/readline/rlconf.h

## Purpose
Compile-time feature configuration defaults for Readline build.

## Important Symbols / Config
- Enabled features: `VI_MODE`, `VISIBLE_STATS`, `COLOR_SUPPORT`, `HANDLE_SIGNALS`, `PREFIX_META_HACK`, `READLINE_CALLBACKS`, `DISPLAY_TABS`.
- Config paths: `DEFAULT_INPUTRC`, `SYS_INPUTRC`.
- Prompt mode strings: `RL_EMACS_MODESTR_DEFAULT`, `RL_VI_INS_MODESTR_DEFAULT`, `RL_VI_CMD_MODESTR_DEFAULT` (+ lengths).
- Behavior defaults: `RL_ANSI_TERM_DEFAULT`, `RL_COMMENT_BEGIN_DEFAULT`.

## Dependencies
- Consumed through `rldefs.h` include chain by most modules.

## Integration Role
Sets baseline capabilities and defaults used across display, tty, completion, and signal modules.

## Risks
- Toggling these options changes ABI/behavior footprints across many source files.

## Study Notes
- Acts like built-in policy layer before user/runtime config is parsed.
