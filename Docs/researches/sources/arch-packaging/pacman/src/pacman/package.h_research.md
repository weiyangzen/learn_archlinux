# Research: sources/arch-packaging/pacman/src/pacman/package.h

## Purpose
Exports package display/query helper APIs used across operations.

## Important Symbols
- Detailed dump: `dump_pkg_full`.
- Specific views: `dump_pkg_backups`, `dump_pkg_files`, `dump_pkg_changelog`.
- Shared status lines: `print_installed`, `print_groups`.
- Search renderer: `dump_pkg_search`.

## Dependencies
- libalpm package/database types.

## Integration Role
- Common interface used by `query`, `sync`, and `files` command modules.

## Risks
- API return/format expectations are tightly coupled to CLI UX and scripts parsing output.

## Study Notes
- Header intentionally separates presentation concerns from transaction logic.
