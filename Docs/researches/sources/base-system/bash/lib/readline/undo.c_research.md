# Research: sources/base-system/bash/lib/readline/undo.c

## Purpose
Implements Readline undo infrastructure: recording edit actions, undo grouping, applying undo operations, and synchronizing undo pointers with history entries.

## Important symbols and config
- Global state: `_rl_doing_an_undo`, `_rl_undo_group_level`, `rl_undo_list`.
- Core APIs: `rl_add_undo`, `rl_do_undo`, `rl_begin_undo_group`, `rl_end_undo_group`, `rl_modifying`, `rl_undo_command`, `rl_revert_line`, `rl_free_undo_list`.
- Copy helpers: `_rl_copy_undo_entry`, `_rl_copy_undo_list`.

## Dependencies
- Text operations (`rl_insert_text`, `rl_delete_text`, `rl_copy_text`) and point-fix helpers.
- History integration through `histlib.h` helpers (`_hs_replace_history_data`, `replace_history_entry`, saved-line pointers).
- Memory wrappers from `xmalloc.h`.

## Integration role
Acts as the consistency layer that makes all editing commands reversible and keeps history-entry metadata aligned with current undo chains.

## Risks
- Undo entries can encode relative special values (`-1` => `rl_point`, `-2` => `rl_end`), increasing complexity in replay logic.
- Nested undo group balance is critical; misuse by callers can produce malformed undo streams.
- Tight coupling to history entry data pointers requires careful maintenance when swapping/freeing lists.

## Study notes
- `rl_do_undo` is the primary execution engine; read with `UNDO_BEGIN/UNDO_END` stack behavior in mind.
- `rl_modifying` is the standard pattern for making direct in-place edits undoable.
