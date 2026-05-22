# Research: sources/arch-packaging/pacman/lib/libalpm/add.h

## Purpose
Internal header exposing package upgrade/install commit driver used by transaction code.

## Important Symbols / Config
- `_alpm_upgrade_packages(alpm_handle_t *handle)`: internal transaction-stage function.

## Dependencies
- Includes `db.h`, `alpm_list.h`, `trans.h` for internal types.

## Integration Role
- Serves as narrow interface between transaction orchestration and `add.c` implementation.

## Risks
- Minimal surface; risk is mainly ABI drift if call sites or semantics change without synchronized updates.

## Study Notes
- Header intentionally tiny, indicating most behavior is private to `add.c`.
