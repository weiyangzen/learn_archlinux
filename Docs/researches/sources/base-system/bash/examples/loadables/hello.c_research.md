# Research: sources/base-system/bash/examples/loadables/hello.c

## Purpose
Canonical sample loadable builtin used as teaching template (`hello`).

## Important Symbols/Config
- `hello_builtin`, `hello_builtin_load`, `hello_builtin_unload` demonstrate execution/load/unload hooks.
- Defines `hello_doc` and `struct builtin hello_struct` with required metadata wiring.

## Dependencies
- `loadables.h` central include and standard Bash builtin API contracts.

## Integration Role
Reference implementation for new builtin authors.

## Risks
- Educational only; not hardened for realistic option parsing or error paths.

## Study Notes
Read this first when learning expected symbol names and lifecycle hooks.
