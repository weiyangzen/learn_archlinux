# sync.h Research

## Purpose
Declares internal sync transaction stage functions.

## Important Symbols / Config
- `_alpm_sync_prepare(alpm_handle_t*, alpm_list_t**)`
- `_alpm_sync_load(alpm_handle_t*, alpm_list_t**)`
- `_alpm_sync_check(alpm_handle_t*, alpm_list_t**)`
- `_alpm_sync_commit(alpm_handle_t*)`

## Dependencies
- ALPM core types and list semantics.

## Integration Role
Primary interface used by `trans.c` to execute add/upgrade transaction stages.

## Risks
- Stage ordering is mandatory; callers bypassing sequence risk inconsistent transaction state.

## Study Notes
These functions map directly to transactional phases (prepare/load/check/commit), which simplifies reasoning and instrumentation.
