# trans.c Research

## Purpose
Implements high-level transaction state machine: init, prepare, commit, interrupt, release, plus scriptlet execution helper.

## Important Symbols / Config
- `alpm_trans_init`: lock handling + transaction allocation.
- `alpm_trans_prepare`: arch validation, route to remove vs sync prepare, dependency sort.
- `alpm_trans_commit`: sync/remove load-check-commit flow, hooks, transaction events/logging.
- `alpm_trans_interrupt`: async-safe transition to `STATE_INTERRUPTED`.
- `alpm_trans_release`, `_alpm_trans_free`: cleanup and unlock.
- `_alpm_runscriptlet`: extracts/copies install script, chroot execution of pre/post actions.
- Read-only accessors: `alpm_trans_get_flags`, `alpm_trans_get_add`, `alpm_trans_get_remove`.

## Dependencies
- Remove/sync subsystems, deps sorting, hooks, util/chroot exec, DB lock management.

## Integration Role
This is the orchestration spine coordinating all package operations while enforcing state transitions and lock discipline.

## Risks
- Transaction-state misuse by callers can abort operations; assertions are strict.
- Scriptlet execution path depends on filesystem/chroot correctness and can fail after partial transaction progress.

## Study Notes
Commit path is intentionally split by target type (`add` present => sync path, else pure remove), but both share hooks/events and lock lifecycle.
