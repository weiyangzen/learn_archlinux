# remove.c Research

## Purpose
Implements package removal transaction behavior for libalpm: target registration, dependency-safe remove preparation, file unlink/backup handling, and per-package/system-wide removal execution.

## Important Symbols / Config
- `alpm_remove_pkg`: validates handle/transaction state and appends duplicated local package to `trans->remove`.
- `_alpm_remove_prepare`: resolves recursive/cascade/needed semantics and emits dep-check events.
- `remove_prepare_cascade`, `remove_prepare_keep_needed`: mutate remove target set based on dependency breakage policy.
- `remove_notify_needed_optdepends`: emits `ALPM_EVENT_OPTDEP_REMOVAL`.
- `unlink_file`, `remove_package_files`: core filesystem deletion logic with pacsave preservation (`shift_pacsave`) and skip rules.
- `_alpm_remove_single_package`, `_alpm_remove_packages`: scriptlet hooks, DB/cache removal, optional `ldconfig`.
- Transaction flags heavily influence behavior: `NODEPS`, `CASCADE`, `UNNEEDED`, `RECURSE`, `NOSAVE`, `DBONLY`, `NOSCRIPTLET`.

## Dependencies
- Internal modules: `deps`, `db`, `backup`, `filelist`, `util`, `trans`, `log`, `package`.
- OS primitives: `stat`, `llstat`, `unlink`, `rmdir`, `rename`, directory traversal, regex.

## Integration Role
Called by transaction layer (`trans.c`) during remove-only commit and also by sync commit for replacement/conflict removals.

## Risks
- Complex edge handling around mountpoints, non-empty directories, and file ownership overlap.
- Best-effort error accumulation in file removal can leave partial state.
- PATH length boundary checks are present but still an operational sensitivity for deep roots.

## Study Notes
Key mental model: remove path is split into planning (`_alpm_remove_prepare`) and execution (`_alpm_remove_packages`), with conservative file preservation (`noupgrade`, backup hashes, pacsave rotation).
