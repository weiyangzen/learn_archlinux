# deps.c Research

## Purpose
Implements dependency parsing/comparison, dependency checking, topological sorting with cycle detection, recursive dependency expansion, and repository-based dependency resolution.

## Important Symbols And Config
- Parsing/comparison: `alpm_dep_from_string`, `_alpm_depcmp_literal`, `_alpm_depcmp_provides`, `_alpm_depcmp`, `alpm_dep_compute_string`.
- Checking: `alpm_checkdeps`, `alpm_find_satisfier`, `alpm_find_dbs_satisfier`.
- Sorting: `_alpm_sortbydeps` (graph DFS).
- Resolution: `_alpm_resolvedeps`, internal `resolvedep` provider selection.
- Recursive remove expansion: `_alpm_recursedeps`.
- Transaction flag influence: `ALPM_TRANS_FLAG_NODEPVERSION`.

## Dependencies
- Uses package/db caches, graph helpers, transaction state, handle callbacks (`QUESTION`).
- Depends on version compare and provide/depend list semantics.

## Integration Role
- Dependency correctness engine for prepare stage of install/upgrade/remove operations.
- Creates `alpm_depmissing_t` diagnostics and drives provider selection behavior.

## Risks
- Resolver recursion and mutable list rollback logic are error-prone.
- Nodepversion mode intentionally loosens constraints; can hide version-specific issues.
- Outcome can vary based on callback answers and db/provider ordering.

## Study Notes
- Sorter adds local dependency vertices lazily to avoid unnecessary full graph growth.
- Resolver prefers literal package matches before provide-based matches.
