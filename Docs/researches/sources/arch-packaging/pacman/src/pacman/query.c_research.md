# Research: sources/arch-packaging/pacman/src/pacman/query.c

## Purpose
Implements local query mode (`-Q`): package/file ownership lookup, local search, group listing, filtering (explicit/deps/native/foreign/unrequired/upgrades), and optional integrity/list/changelog/detail output.

## Important Symbols
- Entry point: `pacman_query`.
- File-owner path: `query_fileowner`, `search_path`, `lrealpath`, `print_query_fileowner`.
- Search/group paths: `query_search`, `query_group`.
- Filtering and rendering:
  - `filter` and helpers `pkg_get_locality`, `is_unrequired`
  - `display` (routes to check/list/info/changelog/plain output)

## Dependencies
- Local DB and optional sync DB visibility via libalpm.
- `package.c` for output formatting and `check.c` for `-Qk/-Qkk` validation.
- `conf` flags controlling mode matrix.

## Integration Role
- Dispatch target for `PM_OP_QUERY` in main CLI.
- Provides most read-only package introspection features users rely on.

## Risks
- Filter interactions can produce unintuitive empty results; command validation in `pacman.c` is critical.
- Owner lookup path canonicalization and root-prefix logic can be edge-case sensitive on unusual filesystems.

## Study Notes
- Supports querying package files directly via `--file` (`alpm_pkg_load`) without local-db presence.
