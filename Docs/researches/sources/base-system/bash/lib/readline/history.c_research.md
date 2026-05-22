# history.c Research

## Purpose
Core in-memory history list implementation: storage, navigation, insertion, replacement, removal, stifling, and state snapshot/restore.

## Important Symbols / Config
- Core storage state:
  - `real_history`, `the_history`, `real_history_size`, `history_size`
  - `history_length`, `history_offset`, `history_base`
  - `history_stifled`, `history_max_entries`, `max_input_history`
- Notable algorithms:
  - Adaptive growth via `history_list_grow_size()` (rough sqrt scaling).
- Public APIs include:
  - `using_history`, `history_get_history_state`, `history_set_history_state`
  - `add_history`, `replace_history_entry`, `remove_history(_range)`
  - `stifle_history/unstifle_history`, `clear_history`, navigation/search helpers.
- Internal helpers exposed via `histlib.h`:
  - `_hs_append_history_line`, `_hs_replace_history_data`, `_hs_search_history_data`, `_hs_at_end_of_history`.

## Dependencies
- Public type/contracts from `history.h`.
- Utility macros from `histlib.h`.
- Time helper `getnow()` via `posixtime.h` for timestamps.

## Integration Role
- Canonical runtime data model used by all other history subsystems (search, expansion, file I/O, readline history UI).
- Provides the history entry lifecycle semantics that higher modules rely on.

## Risks
- Global mutable state, not thread-safe.
- Data ownership of `histdata_t` is caller-defined; misuse can leak or dangle.
- Pointer-window model (`the_history` can slide into `real_history`) is efficient but subtle.

## Study Notes
- `add_history()` handles both stifled and growable modes; stifled mode advances window and increments `history_base`.
- Timestamp strings are stored as text (prefixed by `history_comment_char`) rather than raw `time_t`.
