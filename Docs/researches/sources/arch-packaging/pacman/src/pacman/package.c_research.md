# Research: sources/arch-packaging/pacman/src/pacman/package.c

## Purpose
Package presentation and metadata formatting layer for query/sync/files operations.

## Important Symbols
- Rich package dump: `dump_pkg_full`.
- Auxiliary dumpers: `dump_pkg_backups`, `dump_pkg_files`, `dump_pkg_changelog`, `dump_pkg_search`.
- Display helpers: `print_installed`, `print_groups`, aligned localized title generation (`make_aligned_titles`).
- Dependency list formatting: `deplist_display`, `optdeplist_display`.

## Dependencies
- libalpm package metadata APIs: deps, groups, signatures, validation, required-by/optional-for computation, changelog, backup metadata.
- Global color/output config and terminal width helpers.

## Integration Role
- Shared by `query.c`, `sync.c`, and `files.c` to keep display behavior consistent.
- Central place where human-readable package records are composed.

## Risks
- Presentation logic is broad and locale-aware (wide-char width alignment); output alignment issues can appear with uncommon locales/terminals.
- Performs additional metadata computations (required-by, optional-for, backup hash checks) that can add latency.

## Study Notes
- `dump_pkg_full` has nuanced behavior by package origin (`syncdb`, `localdb`, `file`).
- Includes signature/key display for sync packages when extended info requested.
