# misc.c Research

## Purpose
Collects miscellaneous bindable behaviors: numeric arguments, history line save/restore/revert workflows, history navigation commands, operate-and-get-next, and editing-mode toggles.

## Important Symbols / Config
- Numeric argument context:
  - `_rl_argcxt`, `_rl_arg_init`, `_rl_arg_dispatch`, `rl_digit_argument`, `rl_universal_argument`.
- History edit tracking:
  - `_rl_saved_line_for_history`
  - `_rl_history_preserve_point`, `_rl_history_saved_point`
  - save/replace/unsave APIs (`rl_maybe_save_line`, `_rl_maybe_replace_line`, `rl_maybe_unsave_line`).
- History navigation commands:
  - `rl_get_previous_history`, `rl_get_next_history`, `rl_beginning_of_history`, `rl_end_of_history`, `rl_fetch_history`.
- Other:
  - `rl_operate_and_get_next`
  - mode controls `rl_vi_editing_mode`, `rl_emacs_editing_mode`, `rl_overwrite_mode`.

## Dependencies
- Deep coupling to history library (`history_list`, `replace_history_entry`, offsets).
- Undo list ownership (`rl_undo_list`, `_rl_free_undo_list`, `rl_do_undo`).
- Keymap/mode globals from Readline core.

## Integration Role
- Coordinates line buffer + history synchronization while user moves through history and edits entries.
- Enforces canonical numeric-argument behavior for many commands.

## Risks
- Undo-list pointer migration between line buffer and history entry data is subtle; misuse can leak or invalidate pointers.
- History point preservation behavior can surprise in mixed mode/keymap flows.

## Study Notes
- `_rl_revert_previous_lines` / `_rl_revert_all_lines` perform destructive undo replay across history entries.
- `rl_operate_and_get_next` uses startup-hook indirection to select next history line after accept.
