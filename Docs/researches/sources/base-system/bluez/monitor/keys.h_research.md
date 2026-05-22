# Research: `sources/base-system/bluez/monitor/keys.h`

## Purpose
Declares key-store lifecycle, update, and identity-resolution APIs for monitor modules.

## Important symbols/config
- Setup/teardown:
  - `keys_setup()`
  - `keys_cleanup()`
- Update calls:
  - `keys_update_identity_key(...)`
  - `keys_update_identity_addr(...)`
  - `keys_add_identity(...)`
- Query:
  - `keys_resolve_identity(...)`

## Dependencies
- Types from `<stdint.h>` and `<stdbool.h>`.

## Integration role
Consumed by `main.c` for lifecycle and by protocol decoders (notably SMP paths in `l2cap.c`) to feed identity data.

## Risks
- API has no explicit error returns for setup/update operations, so callers cannot detect internal failures.

## Study notes
- `keys_add_identity(...)` is useful when both identity address and IRK are available at once; the update pair supports split arrival order.

