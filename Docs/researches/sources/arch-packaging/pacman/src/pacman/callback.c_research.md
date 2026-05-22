# Research: sources/arch-packaging/pacman/src/pacman/callback.c

## Purpose
Implements libalpm callback handlers for events, questions, transaction progress, download progress, and logging; owns pacman’s interactive/visual terminal behavior.

## Important Symbols
- Event and prompt handlers: `cb_event`, `cb_question`, `cb_progress`, `cb_download`, `cb_log`.
- Multi-download UI model:
  - `struct pacman_progress_bar`
  - `struct pacman_multibar_ui`
  - `multibar_ui` global state
- Timing and redraw control: `get_time_ms`, `get_update_timediff`, `update_bar_stats`.
- Progress rendering: `fill_progress`, `draw_pacman_progress_bar`, `dload_*_event`.
- Deferred output handling during progress bars: `on_progress`, `output`, `flush_output_list`.

## Dependencies
- libalpm event/question/download callback types.
- Global config (`config`) for UI flags (`quiet`, `noprogressbar`, `chomp`, color strings, `noask`, `ask`, `op_s_downloadonly`, `print`).
- `util.*` console helpers and question helpers (`yesno`, `noyes`, cursor movement, width detection).

## Integration Role
- Registered in `conf.c:setup_libalpm()` as the user-facing behavior layer for all transactions and downloads.
- Bridges low-level transaction state from libalpm into stable CLI UX, including conflict prompts and detailed dependency break messaging.

## Risks
- Stateful terminal cursor math is complex; regressions can corrupt terminal layout under edge event orderings.
- Uses `assert` in download-bar lookup paths (`find_bar_for_filename`); unexpected callback sequences can hard abort.
- Rendering logic assumes terminal behavior and width APIs; nonstandard terminals may degrade output.

## Study Notes
- `multibar_move_completed_up()` is exposed to allow reordering completed download bars (enabled before commit in sync path).
- `.sig` download events are explicitly suppressed in `cb_download` to reduce noise.
