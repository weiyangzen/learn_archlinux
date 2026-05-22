# keymaps.c Research

## Purpose
Allocates, clones, initializes, and frees Readline keymaps (command bindings indexed by input bytes plus catch-all slot).

## Important Symbols / Config
- Includes static keymap definitions via `emacs_keymap.c` and optional `vi_keymap.c`.
- APIs:
  - `rl_make_bare_keymap`
  - `rl_empty_keymap`
  - `rl_copy_keymap`
  - `rl_make_keymap` (default self-insert/rubout setup)
  - `rl_discard_keymap`, `rl_free_keymap`.

## Dependencies
- `readline.h`/`keymaps.h` types and command pointers.
- `xmalloc` allocation helpers.

## Integration Role
- Foundation for binding resolution and mode switching throughout Readline.
- Supports nested keymaps (`ISKMAP`) and macro entries (`ISMACR`) for prefix commands and key macros.

## Risks
- `rl_copy_keymap` is shallow for macro strings and child keymaps; aliasing is intentional but easy to misuse.
- Recursive disposal in `rl_discard_keymap` assumes valid tree structure.

## Study Notes
- `KEYMAP_SIZE` semantics come from header; initialization covers ASCII and optionally 8-bit range.
