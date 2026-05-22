# Research: sources/base-system/bash/examples/loadables/mypid.c

## Purpose
Demonstrates enabling a dynamic shell variable `${MYPID}` via a loadable builtin and proper unload cleanup.

## Important Symbols/Config
- `enable_mypid_builtin` installs variable using `INIT_DYNAMIC_VAR` macro.
- `get_mypid` updates variable value to current `getpid()` on access.
- `enable_mypid_builtin_unload` unbinds variable to avoid dangling function pointers.

## Dependencies
- Bash variable internals (`dynamic_value`, `assign_func`, `bind_variable`, `unbind_variable`).

## Integration Role
Educational sample for dynamic variable hooks rather than command behavior.

## Risks
- Uses internal variable hooks; misuse can cause memory safety issues on unload.

## Study Notes
Key lesson is lifecycle hygiene: always unbind dynamic vars in unload hook.
