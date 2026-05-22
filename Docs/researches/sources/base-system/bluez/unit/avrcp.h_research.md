# Research: `sources/base-system/bluez/unit/avrcp.h`

## Purpose
Minimal public declaration header for unit-local AVRCP service bridge registration and device connect/disconnect controls.

## Important symbols and configuration
- `bt_avrcp_register(struct ipc *ipc, const bdaddr_t *addr, uint8_t mode)`
- `bt_avrcp_unregister(void)`
- `bt_avrcp_connect(const bdaddr_t *dst)`
- `bt_avrcp_disconnect(const bdaddr_t *dst)`

## Dependencies
- Depends on `struct ipc` and Bluetooth address types from included compilation units.

## Integration role
Used by service orchestration code to start/stop AVRCP HAL bridge and trigger explicit remote connect/disconnect operations.

## Risks and edge cases
- No inline documentation for `mode`; caller must infer semantics from implementation.
- Very thin header means behavior contract is mostly implicit in `avrcp.c`.

## Study notes
- Treat this as an entry-point surface only; almost all meaningful behavior is in implementation file.
