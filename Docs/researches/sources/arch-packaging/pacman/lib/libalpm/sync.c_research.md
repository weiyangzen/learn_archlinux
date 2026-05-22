# sync.c Research

## Purpose
Implements sync/upgrade transaction lifecycle: sysupgrade target selection, dependency/conflict resolution, download planning/retrieval, keyring/integrity checks, package loading, and final sync commit.

## Important Symbols / Config
- Upgrade selection: `alpm_sync_get_new_version`, `alpm_sync_sysupgrade`, `check_literal`, `check_replacers`.
- Group package expansion: `alpm_find_group_pkgs`.
- Prepare stage: `_alpm_sync_prepare` (resolvedeps, inter/outer conflicts, remove-list build, download-size prep).
- Download/integrity stage: `download_files`, `find_dl_candidates`, `check_keyring` (GPGME), `check_validity`, `load_packages`.
- Commit/check APIs: `_alpm_sync_load`, `_alpm_sync_check`, `_alpm_sync_commit`.
- Signature and validation policy is sourced from DB siglevel flags (`ALPM_SIG_PACKAGE*`).

## Dependencies
- Internal modules: `deps`, `conflict`, `diskspace`, `dload`, `remove`, `add`, `signing`, `util`, `db`, `package`.
- User interaction via question callbacks for replacements/conflicts/corruption/key import.

## Integration Role
Core “install/upgrade” engine invoked by transaction orchestrator (`trans.c`) after transaction enters prepared state.

## Risks
- Large state machine with many interactive branches; failure handling is nontrivial and can leave partially transformed in-memory transaction lists.
- Trust and integrity paths depend on external key/material availability.
- Filename collisions and package/db metadata mismatches are explicitly guarded but high-impact when triggered.

## Study Notes
The sync path is layered:
1. Solve graph/state (`_alpm_sync_prepare`)
2. Materialize artifacts (`_alpm_sync_load`)
3. Safety gate (`_alpm_sync_check`)
4. Apply mutations (`_alpm_sync_commit`)
