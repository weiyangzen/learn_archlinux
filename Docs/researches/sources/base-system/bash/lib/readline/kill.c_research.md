# kill.c Research

## Purpose
Manages kill-ring storage and implements kill/yank editing commands, region operations, argument yanks from history, and bracketed paste text capture utilities.

## Important Symbols / Config
- Kill ring state:
  - `rl_kill_ring`, `rl_kill_index`, `rl_kill_ring_length`, `rl_max_kills`.
- Core ring ops:
  - `_rl_copy_to_kill_ring`, `rl_kill_text`.
- User commands:
  - word/line/region kill variants
  - `rl_yank`, `rl_yank_pop`, `rl_vi_yank_pop`
  - `rl_yank_nth_arg`, `rl_yank_last_arg`
- Bracketed paste helpers:
  - `_rl_bracketed_text`
  - `rl_bracketed_paste_begin`
  - `_rl_bracketed_read_key`, `_rl_bracketed_read_mbstring`.

## Dependencies
- Readline editing primitives (`rl_copy_text`, `rl_delete_text`, mark/undo helpers).
- History APIs (`previous_history`, `history_arg_extract`).
- Macro subsystem hook `_rl_add_macro_char` while recording.

## Integration Role
- Provides Emacs/Vi-compatible text deletion/yank semantics.
- Feeds search and command input codepaths through bracketed-paste-safe readers.

## Risks
- Ring append/prepend behavior depends on `_rl_last_command_was_kill` and mode; subtle UX regressions possible.
- Word boundary logic in classic unix rubout helpers is mostly byte/ASCII-centric in places.
- `rl_set_retained_kills` currently stub-like (returns 0), indicating incomplete configurability.

## Study Notes
- Consecutive kills coalesce into one slot (except certain mode cases), matching traditional kill-ring behavior.
- Bracketed paste reader strips terminal suffix before insertion.
