# Research: sources/base-system/bluez/src/shared/micp.h

## Purpose
Public declarations and key struct layouts for Microphone Control Profile module.

## Important symbols/config
- Exposed objects: `bt_micp`, `bt_mics`, `bt_micp_db`.
- Lifecycle API: `bt_micp_new/ref/unref`, attach/detach, debug/user-data setters.
- Session callbacks: attach/detach registration and ready registration APIs.
- Utility accessor: `micp_get_mics`.

## Dependencies
- `io.h`, `gatt-client.h`, and GATT DB/ATT types.

## Integration role
Defines host-side integration contract for applications and other BlueZ modules controlling microphone state.

## Risks
- Header exposes internal-ish structs; ABI/field coupling risk is higher than pure opaque handles.

## Study notes
- Function set indicates mixed client/server responsibility in one module.
