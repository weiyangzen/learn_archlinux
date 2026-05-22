# Research: sources/arch-packaging/pacman/src/pacman/ini.c

## Purpose
Implements a small pacman-style INI parser with callback-driven section/directive processing.

## Important Symbols
- `parse_ini(const char *file, ini_parser_fn cb, void *data)`.
- Parsing behavior:
  - Skips blank lines and `#` comments.
  - Emits section-start callbacks (`key/value` NULL).
  - Emits directive callbacks with mutable `key` and `value` buffers.
  - Propagates callback non-zero return as immediate stop.

## Dependencies
- `util-common` helpers: `safe_fgets`, `strtrim`.
- Standard string splitting via `strsep` and dynamic section-name allocation.

## Integration Role
- Shared parser backend for config parsing in `conf.c` and include handling.

## Risks
- Simple grammar: no advanced INI escaping semantics beyond split-at-first-`=`.
- Callback contract requires callers not to retain transient `key/value` buffers beyond call scope.

## Study Notes
- On file-open/read errors, callback is invoked with null section/key/value and errno preserved semantics.
