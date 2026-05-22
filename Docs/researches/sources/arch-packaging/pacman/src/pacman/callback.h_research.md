# Research: sources/arch-packaging/pacman/src/pacman/callback.h

## Purpose
Public callback interface for pacman’s libalpm integration and download progress UI tuning.

## Important Symbols
- `cb_event`, `cb_question`, `cb_progress`, `cb_download`, `cb_log`.
- `multibar_move_completed_up(bool)` toggle for multi-download bar ordering.

## Dependencies
- libalpm callback-related types (`alpm_event_t`, `alpm_question_t`, `alpm_progress_t`, `alpm_download_event_type_t`, `alpm_loglevel_t`).

## Integration Role
- Included by `conf.c` to register callbacks with `alpm_option_set_*cb`.
- Included by transaction flows that adjust multibar behavior before commit.

## Risks
- Interface-level changes require synchronized updates in `callback.c` and registration sites.

## Study Notes
- `cb_log` is annotated with `format(printf, 3, 0)` for compile-time format safety.
