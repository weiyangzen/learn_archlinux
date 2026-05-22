# isearch.c Research

## Purpose
Implements incremental interactive history search (forward/reverse), including keymap-aware control flow, search-string editing, and callback-compatible operation.

## Important Symbols / Config
- Globals:
  - `_rl_isearch_terminators`
  - `_rl_iscxt` (active search context)
  - `_rl_search_case_fold`
- Context lifecycle:
  - `_rl_scxt_alloc`, `_rl_scxt_dispose`
  - `_rl_isearch_init`, `_rl_isearch_fini`, `_rl_isearch_cleanup`
- Core loop functions:
  - `rl_search_history` (driver)
  - `_rl_search_getchar`, `_rl_isearch_dispatch`
  - callback entry `_rl_isearch_callback`.
- Supports opcodes for reverse/forward repeat, rubout, abort, yank word/rest, bracketed paste, quoted insert.

## Dependencies
- History access (`history_list`, `previous_history`, `where_history`).
- Readline command/keymap primitives, pending-command mechanism, bracketed paste helpers.
- Multibyte comparison/character stepping utilities.

## Integration Role
- User-facing search UX layer on top of history and input subsystems.
- Preserves/restores line, mark, point, keymap, and prompt state around search sessions.

## Risks
- State-heavy dispatch logic (negative opcode encoding + keymap transitions) is complex.
- Correct handling of pending input and escape-prefix behavior is timing-sensitive.
- Not thread-safe; single global active context.

## Study Notes
- Terminators default to ESC and C-J (`"\033\012"`), but ESC may be re-injected as prefix when extra input is queued.
- Search compares across current buffer + history snapshot lines, with duplicate-line skip heuristics.
