# macro.c Research

## Purpose
Implements keyboard macro definition, nesting, playback, and input-source stacking for Readline.

## Important Symbols / Config
- Runtime macro input state:
  - `rl_executing_macro`, `executing_macro_index`
  - stack `macro_list` (`saved_macro` linked list)
  - `macro_level` with `MAX_MACRO_LEVEL` guard.
- Definition buffer state:
  - `current_macro`, `current_macro_size`, `current_macro_index`.
- APIs:
  - `_rl_with_macro_input`, `_rl_next_macro_key`, `_rl_peek_macro_key`, `_rl_prev_macro_key`
  - `rl_start_kbd_macro`, `rl_end_kbd_macro`, `rl_call_last_kbd_macro`, `rl_print_last_kbd_macro`
  - `rl_push_macro_input`.

## Dependencies
- Readline state flags (`RL_STATE_MACROINPUT`, `RL_STATE_MACRODEF`).
- Display/error helpers (`_rl_errmsg`, `_rl_abort_internal`, prompt refresh).

## Integration Role
- Macro playback is treated as an alternate key source consumed by `rl_read_key` path.
- Supports nested macro execution by pushing/restoring prior macro contexts.

## Risks
- Deep nesting beyond `MAX_MACRO_LEVEL` aborts execution.
- Macro content memory ownership is manual; malformed caller usage can leak or double-free.

## Study Notes
- Callback mode has slightly different end-of-macro pop timing to keep state coherent.
- Recursive macro definition is explicitly blocked during active macro definition.
