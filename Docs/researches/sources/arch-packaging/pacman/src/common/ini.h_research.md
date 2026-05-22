# Research: sources/arch-packaging/pacman/src/common/ini.h

## Purpose
Declares the public interface for the shared INI parser used in pacman common code.

## Important Symbols and Contracts
- `typedef int (ini_parser_fn)(const char *file, int line, const char *section, char *key, char *value, void *data);`
  - Callback receives source file path, line number, section name, key/value pair, and opaque user data.
  - Return value controls parse continuation (`0` continue, non-zero stop).
- `int parse_ini(const char *file, ini_parser_fn cb, void *data);`
  - Entry point for parsing and callback dispatch.

## Dependencies
- Header guard: `PM_INI_H`.
- No external includes required in this header itself; relies on consumer and implementation context.

## Integration Role
Serves as ABI/API boundary between the parser implementation (`ini.c`) and any config parser logic in other pacman components.

## Risks and Usage Notes
- `key` and `value` are mutable buffers owned by parser implementation; callback users should copy if persistence is needed.
- `section` lifetime differs from key/value (documented in implementation comments), so consumers must respect ownership/lifetime assumptions.

## Study Notes
- The callback-driven interface enables reuse for multiple config syntaxes that share INI-like structure but differ in semantic validation.
