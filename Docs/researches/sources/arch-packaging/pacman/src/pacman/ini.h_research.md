# Research: sources/arch-packaging/pacman/src/pacman/ini.h

## Purpose
Declares callback type and public API for pacman INI parsing.

## Important Symbols
- `typedef int (ini_parser_fn)(...)`
- `int parse_ini(const char *file, ini_parser_fn cb, void *data);`

## Dependencies
- None beyond C types in signature.

## Integration Role
- Used by `conf.c` to parse main and included config files with section-aware callbacks.

## Risks
- Callback misuse (buffer lifetime assumptions) can cause logic bugs in consumers.

## Study Notes
- Header keeps parser interface intentionally narrow and generic.
