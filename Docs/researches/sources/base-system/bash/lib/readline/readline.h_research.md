# Research: sources/base-system/bash/lib/readline/readline.h

## Purpose
Primary public API and state contract for GNU Readline, including command bindings, hooks, completion API, and global state flags.

## Important Symbols / Config
- Version macros: `RL_READLINE_VERSION` (`0x0803`), major/minor.
- Core types: `UNDO_LIST`, `FUNMAP`, `struct readline_state`, `enum undo_code`.
- Massive command prototype surface (`rl_*`) for editing, vi/emacs modes, completion, history, macros, tty control.
- Global variables for embedders: prompt/buffer positions, hooks, completion behavior, signal policy, keymap state.
- State bitmask constants: `RL_STATE_*` plus macros `RL_SETSTATE`, `RL_UNSETSTATE`, `RL_ISSTATE`.

## Dependencies
- Pulls `rltypedefs.h`, `keymaps.h`, `tilde.h`, `rlstdc.h` (directly or via installed include paths).

## Integration Role
Defines the boundary between Readline internals and consuming applications; also used internally for shared function declarations.

## Risks
- API is broad and global-state-heavy; consumer misuse can destabilize editing loop behavior.
- Some declarations are intentionally undocumented/legacy and may vary in stability.

## Study Notes
- Use this file as index: find symbol here, then inspect implementation module.
- `RL_STATE_*` flags are essential for reasoning about callback mode and signal-safe paths.
