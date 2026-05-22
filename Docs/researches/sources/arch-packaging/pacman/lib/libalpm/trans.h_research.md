# trans.h Research

## Purpose
Defines internal transaction state enum/structure and core helper prototypes.

## Important Symbols / Config
- `alpm_transstate_t`: `STATE_IDLE`, `STATE_INITIALIZED`, `STATE_PREPARED`, `STATE_DOWNLOADING`, `STATE_COMMITTING`, `STATE_COMMITTED`, `STATE_INTERRUPTED`.
- `alpm_trans_t` fields:
1. `flags`
2. `state`
3. `unresolvable`, `add`, `remove`, `skip_remove` lists
- APIs: `_alpm_trans_free`, `_alpm_trans_init`, `_alpm_runscriptlet`.

## Dependencies
- Includes public `alpm.h` and list/type structures.

## Integration Role
Canonical in-memory transaction contract shared by remove/sync/orchestrator modules.

## Risks
- Shared mutable lists across subsystems require careful ownership rules (e.g., duplicated vs borrowed package objects).

## Study Notes
`skip_remove` is critical for conflict-resolution side effects; it influences removal file skipping in `remove.c`.
