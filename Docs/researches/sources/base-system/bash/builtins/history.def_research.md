# Research: sources/base-system/bash/builtins/history.def

## Purpose
Implements `history` builtin for listing, deleting, clearing, persisting, loading, and expansion-print operations over Bash history list.

## Important symbols and config
- Entry point: `history_builtin`.
- Flag bitmask model (`AFLAG/RFLAG/WFLAG/NFLAG/SFLAG/PFLAG/CFLAG/DFLAG`).
- Core helpers: `display_history`, `push_history`, `expand_and_print_history`.
- Timestamp rendering via `histtime` and `HISTTIMEFORMAT`.
- Delete supports single index and range (`-d start-end`), including negative offsets from list end.

## Dependencies
- Compile gate: `$DEPENDS_ON HISTORY`.
- Uses Readline history APIs and Bash wrappers (`bash_clear_history`, `bash_delete_histent`, `maybe_append_history`, `read_history_range`).
- Integrates with session counters (`history_lines_in_file`, `history_lines_this_session`, `force_append_history`).

## Integration role
Central state manager between in-memory command history and `$HISTFILE`, including incremental sync workflows (`-a`, `-n`).

## Risks and edge cases
- Index arithmetic mixes `history_base`, `history_length`, and negative offsets; easy source of off-by-one bugs.
- `history -s` removal/addition logic depends on command-oriented history internals.
- Error policy differs by interactive context when filename/HISTFILE missing.

## Study notes
- Test compound-command and command-substitution interactions for `-s`, `-p`, and deletion flags.
- Compare semantics with `fc` to keep history numbering and “current command” exclusion consistent.
