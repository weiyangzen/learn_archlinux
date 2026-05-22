# Research: sources/base-system/bash/lib/readline/vi_mode.c

## Purpose
Implements vi emulation behavior on top of Readline: mode switching, motions, operators (`c/d/y`), redo (`.`), replace mode (`R`), vi searches/marks/matching, and command-specific undo semantics.

## Important symbols and config
- State globals: `_rl_vi_last_command`, `_rl_vi_redoing`, `_rl_vi_doing_insert`, `_rl_vimvcxt`, `vi_insert_buffer`, mark table `vi_mark_chars[]`.
- Mode APIs: `rl_vi_insertion_mode`, `rl_vi_movement_mode`, `rl_vi_insert_mode`, `rl_vi_append_mode`, `rl_vi_append_eol`.
- Operator flow: `rl_vi_delete_to`, `rl_vi_change_to`, `rl_vi_yank_to` via motion context and dispatch helpers.
- Motion/search helpers: word motions (`rl_vi_[f/b/e][word|Word]`), `rl_vi_char_search`, `rl_vi_match`, `rl_vi_bracktype`.
- Replace/overwrite subsystem: `rl_vi_replace`, `rl_vi_overstrike`, bracketed-paste overwrite handler.
- Redo/insert capture: `rl_vi_redo`, `_rl_vi_done_inserting`, `_rl_vi_save_insert`, `_rl_vi_save_replace`.

## Dependencies
- Core Readline text, undo, history, completion, callback machinery.
- Vi keymaps from `vi_keymap.c`.
- Multibyte helpers for correct cursor movement and char replacement in UTF/multibyte locales.

## Integration role
Provides the behavior engine behind vi keymap bindings; orchestrates motion parsing, edit execution, and vi-specific state preservation over Readline primitives.

## Risks
- Complex state machine across modes, callback/non-callback paths, and redo contexts; regressions can be subtle.
- Heavy dependence on undo-group integrity and saved insert buffers for correct `.` semantics.
- Multibyte support introduces extra cursor/math edge cases, especially near line ends and partial characters.

## Study notes
- Core architecture: key command -> optional motion parsing (`_rl_vimotion_cxt`) -> operator dispatch.
- Redo logic is specialized for `i/I/a/A/R` and operator-motion commands; this is the highest-value area for behavior debugging.
