# Research: sources/base-system/bash/lib/readline/terminal.c

## Purpose
Implements Readline terminal capability discovery and terminal I/O control. It initializes termcap strings, determines screen geometry, binds terminal key sequences, and exposes helpers for bell/cursor/meta/keypad/region-color behavior.

## Important symbols and config
- Global behavior toggles: `rl_prefer_env_winsize`, `rl_change_environment`, `_rl_enable_meta`, `_rl_enable_keypad`, `_rl_term_isansi`.
- Screen state: `_rl_screenwidth`, `_rl_screenheight`, `_rl_screenchars`.
- Capability tables and storage: `tc_strings[]`, many `_rl_term_*` capability pointers, `tcap_initialized`.
- Core entry points: `_rl_init_terminal_io`, `_rl_get_screen_size`, `rl_resize_terminal`, `rl_reset_terminal`, `rl_get_termcap`.
- UI controls: `rl_ding`, `_rl_standout_on/off`, `_rl_region_color_on/off`, `_rl_set_cursor`, `_rl_control_keypad`, `_rl_enable_meta_key`.

## Dependencies
- Internal headers: `rlprivate.h`, `rlshell.h`, `xmalloc.h`, `rltty.h`, `tcap.h`.
- External/system: termcap (`tgetent/tgetstr/tgetflag/tputs`), `ioctl`/`tcgetwinsize`, environment access via `sh_get_env_value` and `sh_set_lines_and_columns`.
- Keymap integration with emacs/vi keymaps (`bind_termcap_arrow_keys`).

## Integration role
This file is the terminal abstraction layer for redisplay and keyboard interpretation. Other Readline modules assume these globals and capability pointers are initialized before interactive editing and redisplay operations.

## Risks
- Heavy global mutable state; incorrect init/reset order can produce stale capabilities or wrong screen size.
- Fallback paths for “dumb”/failed termcap intentionally degrade features; behavior may differ significantly across platforms.
- ANSI detection is heuristic and can mismatch non-standard terminals.
- Environment-driven sizing (`LINES`/`COLUMNS`) can conflict with kernel-reported size when applications set unusual values.

## Study notes
- Initialization path in `_rl_init_terminal_io` is the main control-flow hub.
- `tc_strings[]` acts as a capability registry; useful for quick cross-reference.
- Resize path: `_rl_get_screen_size` -> `rl_resize_terminal` -> redisplay refresh.
