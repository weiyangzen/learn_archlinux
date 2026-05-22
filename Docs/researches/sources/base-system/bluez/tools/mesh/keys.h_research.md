# Research: sources/base-system/bluez/tools/mesh/keys.h

## Purpose
Public header for mesh key index/phase bookkeeping and key-binding lookup.

## Important Symbols
- Net key lifecycle and phase APIs.
- App key lifecycle APIs.
- `keys_get_bound_key(app_idx)` for NetKey binding retrieval.
- `keys_subnet_exists(idx)` and `keys_print_keys()` utilities.

## Dependencies
- Implemented in `keys.c`; persistence interactions delegated through `mesh-db` there.

## Integration Role
Used by config client and remote tracking modules to make key-related protocol decisions.

## Risks
- No context object; API is implicitly singleton/global.

## Study Notes
- Keep this API in sync with DB schema expectations (`index`, `boundNetKey`, `phase`).
