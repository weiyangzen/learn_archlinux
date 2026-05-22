# parens.c Research

## Purpose
Implements matching-parenthesis blink behavior when inserting closing delimiters.

## Important Symbols / Config
- User-facing toggles:
  - `rl_blink_matching_paren`
  - `rl_set_paren_blink_timeout(int usec)`.
- Binding control: `_rl_enable_paren_matching(int on_or_off)` updates keymaps.
- Main command: `rl_insert_close`.
- Internal matcher: `find_matching_open` (tracks nesting + quote delimiters).

## Dependencies
- Keymap binding APIs (`rl_bind_key_in_map`) and keymaps (`emacs_standard_keymap`, optional `vi_insertion_keymap`).
- Display/input wait via `rl_redisplay_function` and `select`/`_rl_timeout_select`.

## Integration Role
- Optional UX feature layered on top of core insert command (`_rl_insert_char`) and redisplay loop.
- Respects quote characters (`rl_basic_quote_characters`) while scanning backward.

## Risks
- Matching logic is lexical, not full parser-aware; complex shell syntax can still mismatch.
- Timing/select handling differs by platform availability.

## Study Notes
- Feature modifies runtime key bindings for `)`, `]`, `}` between `rl_insert` and `rl_insert_close` handlers.
