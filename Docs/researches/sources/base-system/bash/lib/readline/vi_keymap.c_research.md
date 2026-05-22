# Research: sources/base-system/bash/lib/readline/vi_keymap.c

## Purpose
Defines static vi-mode keymap tables for Readline command mode (`vi_movement_keymap`) and insert mode (`vi_insertion_keymap`).

## Important symbols and config
- Keymap arrays: `vi_movement_keymap`, `vi_insertion_keymap`.
- Bindings cover control keys, ASCII punctuation/alphanumerics, and extended key slots when `KEYMAP_SIZE > 128`.
- Movement map binds vi operators/motions (`c`, `d`, `y`, `w`, `b`, `e`, search commands, etc.).
- Insertion map mostly routes printable input to `rl_insert`, with selected control-command overrides.

## Dependencies
- `readline.h` command function declarations and keymap types.
- Runtime behavior depends on function implementations in `text.c`, `vi_mode.c`, history/completion modules.

## Integration role
Supplies the dispatch tables switched by vi mode transitions (`rl_vi_insertion_mode`, `rl_vi_movement_mode` in `vi_mode.c`).

## Risks
- Static table correctness is critical; single wrong binding changes user-visible editor semantics.
- Extended character ranges default to insertion; locale/encoding expectations depend on broader multibyte logic elsewhere.
- Some maps/sections are legacy or disabled (`#if 0` escape keymap block), which can confuse maintenance.

## Study notes
- Best read as data: compare command-map vs insertion-map behavior for same key.
- Operator and motion bindings map directly to functions implemented in `vi_mode.c`.
