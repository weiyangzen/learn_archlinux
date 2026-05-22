# Research: sources/arch-packaging/pacman/src/pacman/sync.c

## Purpose
Implements sync-mode (`-S`) workflows: repo refresh, search/info/group/list, cache/db cleanup, target/group resolution, system upgrade, and transaction prepare/commit execution.

## Important Symbols
- Entry points: `pacman_sync`, `sync_prepare_execute`.
- Cleanup flows: `sync_cleancache`, `sync_cleandb`, `sync_cleandb_all`.
- Query-like sync views: `sync_search`, `sync_group`, `sync_info`, `sync_list`.
- Transaction build and target resolution:
  - `process_target`, `process_targname`, `process_group`, `process_pkg`, `sync_trans`
  - `get_db`, `group_exists`
- Error rendering: `print_broken_dep`, file-conflict and invalid package reporting in commit path.

## Dependencies
- libalpm sync db APIs, transaction APIs, and dependency/conflict structures.
- `package.c` display helpers and `callback.c` download bar mode toggle.
- shared prompt/print utils and config flags (`op_s_*`, `group`, `print`, transaction flags).

## Integration Role
- Primary path for repository-based installs/upgrades and their preview/confirmation UX.
- Reused by upgrade mode through `sync_prepare_execute` after local/remote package loading.

## Risks
- Very broad behavior surface; small flag-handling regressions can materially change install semantics.
- Cache cleanup logic uses filesystem traversal and matching heuristics; careful when modifying keep policies.

## Study Notes
- Commit path enables `multibar_move_completed_up(true)` for cleaner final download display ordering.
