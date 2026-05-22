# remove.h Research

## Purpose
Declares internal remove-transaction entry points used by transaction and sync code.

## Important Symbols / Config
- `_alpm_remove_prepare(alpm_handle_t*, alpm_list_t**)`
- `_alpm_remove_packages(alpm_handle_t*, int run_ldconfig)`
- `_alpm_remove_single_package(alpm_handle_t*, alpm_pkg_t *oldpkg, alpm_pkg_t *newpkg, size_t targ_count, size_t pkg_count)`

## Dependencies
- Includes `db.h`, `alpm_list.h`, `trans.h`.

## Integration Role
Defines the remove-side contract consumed by transaction orchestration (`trans.c`) and sync commit logic (`sync.c`).

## Risks
- Header is minimal; correctness relies on call ordering and transaction state invariants enforced in implementations.

## Study Notes
The `newpkg` parameter in `_alpm_remove_single_package` is key for replacement-aware behavior (skip/delete rules differ versus pure removal).
