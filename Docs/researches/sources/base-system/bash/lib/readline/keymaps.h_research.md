# keymaps.h Research

## Purpose
Public keymap structure and API declarations for Readline key binding infrastructure.

## Important Symbols / Config
- `KEYMAP_ENTRY { type, function }`, `Keymap`, `KEYMAP_SIZE` (257), `ANYOTHERKEY`.
- Entry type tags: `ISFUNC`, `ISKMAP`, `ISMACR`.
- Declares standard keymap arrays:
  - `emacs_standard_keymap`, `emacs_meta_keymap`, `emacs_ctlx_keymap`
  - `vi_insertion_keymap`, `vi_movement_keymap`.
- Keymap manipulation APIs (`rl_make_keymap`, `rl_set_keymap`, `rl_get_keymap_by_name`, etc.).

## Dependencies
- `rltypedefs.h` for `rl_command_func_t`.
- `chardefs.h` and `rlstdc.h` for core macros/types.

## Integration Role
- Contract layer between key binding parser (`bind` functionality), dispatcher, and mode-specific maps.

## Risks
- `function` field multiplexes function pointers, keymap pointers, and macro strings depending on `type`; misuse can corrupt dispatch.

## Study Notes
- Extra slot (`ANYOTHERKEY`) supports subsequence/default matching for key sequences.
