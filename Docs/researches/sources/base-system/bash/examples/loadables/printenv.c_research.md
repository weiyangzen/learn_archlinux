# Research: sources/base-system/bash/examples/loadables/printenv.c

## Purpose
Minimal `printenv` clone builtin.

## Important Symbols/Config
- No options; zero args prints exported environment list.
- One arg prints specific exported variable value/function.
- Uses `maybe_make_export_env` and global `export_env` snapshot.

## Dependencies
- Bash variable/export internals.

## Integration Role
Cheap environment introspection without forking external `printenv`.

## Risks
- Scope limited compared to GNU `printenv` feature set/options.

## Study Notes
Compact example of iterating shell export table vs direct environment array.
