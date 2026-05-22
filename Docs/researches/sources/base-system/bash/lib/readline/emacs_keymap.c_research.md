# Research: `sources/base-system/bash/lib/readline/emacs_keymap.c`

## Purpose
This file defines static Emacs-mode keymaps for Readline as compile-time tables. It maps byte values to command handlers or nested keymaps for standard, Meta, and `C-x` prefix behavior.

## Important Symbols And Config
- Keymap tables:
  - `emacs_standard_keymap`
  - `emacs_meta_keymap`
  - `emacs_ctlx_keymap`
- Entry structure style:
  - each slot uses `{ type, function_ptr }` where `type` is `ISFUNC` or `ISKMAP`.
  - prefix chaining is done by keymap pointers, e.g. `C-x -> emacs_ctlx_keymap`, `ESC -> emacs_meta_keymap`.
- Representative command bindings:
  - completion: `C-i -> rl_complete`, `M-* -> rl_insert_completions`, `M-? / M-= -> rl_possible_completions`
  - motion/edit: `C-a/e/b/f`, `M-b/f`, kill/yank family, transpose operations
  - history/search: `C-r/C-s`, non-incremental Meta searches, history begin/end
  - macro support under `C-x` map: `(`, `)`, `e`
- Conditional key-space:
  - `#if KEYMAP_SIZE > 128` adds extended 8-bit and Latin-1 handling; mostly `rl_insert` or unbound.

## Dependencies
- `readline.h` for command function declarations, map types/macros (`KEYMAP_ENTRY_ARRAY`, `ISFUNC`, `ISKMAP`).
- Command implementations are external in other Readline translation units.

## Integration Role
- Provides default Emacs editing behavior consumed by keymap initialization/switching code elsewhere.
- Directly influences user UX for keypress interpretation before command dispatch.
- Works with completion subsystem by binding completion commands to keyboard events.

## Risks / Maintenance Concerns
- Static table maintenance is error-prone: off-by-one or wrong slot assignments can silently remap keys.
- Casting raw null pointers `(rl_command_func_t *)0x0` is legacy style; readability and static analysis friendliness are limited.
- Behavior differs with `KEYMAP_SIZE`; testing should include both 128-only and extended key-space builds.
- Comments reflect legacy bindings in spots (e.g., arrow-key placeholders); drift between comments and runtime behavior is possible.

## Study Notes
- This file contains bindings only, not behavior logic; follow referenced `rl_*` functions for semantics.
- Treat `emacs_meta_keymap` as ESC-prefix command namespace and `emacs_ctlx_keymap` as secondary prefix layer.
- Useful for debugging "key does nothing" issues: inspect whether a slot is explicitly null vs delegated to lowercase variant (`rl_do_lowercase_version`).
