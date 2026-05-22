# Research: sources/base-system/bash/examples/loadables/getconf.c

## Purpose
`getconf` builtin exposing `sysconf`, `pathconf`, `confstr`, and constant system configuration variables.

## Important Symbols/Config
- Massive static table `vars[]` maps variable names to query class (`SYSCONF`, `PATHCONF`, `CONFSTR`, `CONSTANT`, `UNDEFINED`).
- Entry points: `getconf_one`, `getconf_all`, `getconf_print`, `getconf_internal`.
- `-a` prints all variables; supports POSIX format `name: value`.
- `-v` currently returns `EX_DISKFALLBACK` (not implemented in builtin).

## Dependencies
- libc configuration APIs and fallback `confstr` shim when unavailable.
- Bash builtin parsing/error framework.

## Integration Role
Provides shell-level access to host capability limits and standards conformance knobs.

## Risks
- Table size and conditional compilation complexity make portability maintenance error-prone.
- Some constants are encoded sentinels (`VAL_*`) requiring careful print paths.

## Study Notes
Core value is its exhaustive mapping table; behavior is mostly dispatch plumbing around libc calls.
