# Research: sources/base-system/bluez/emulator/phy.h

## Purpose
Public contract for pseudo-PHY transport layer used by emulator modules.

## Important Symbols / Config
- Opaque `struct bt_phy` lifecycle/refcount APIs.
- Send APIs for single-buffer and vectorized payloads.
- Callback registration for typed packet receive path.
- Packet types and wire structs: `BT_PHY_PKT_ADV`, `BT_PHY_PKT_CONN` and corresponding packed metadata.

## Dependencies
- std bool/int/size types.

## Integration Role
Defines interoperability layer between LE controller logic and broadcast transport implementation.

## Risks
- Packed structs are ABI-sensitive; any change must remain aligned with send/receive peers.

## Study Notes
- Keep in sync with `phy.c` framing and `le.c` expectations.
