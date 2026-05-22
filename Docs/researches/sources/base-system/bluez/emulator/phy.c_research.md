# Research: sources/base-system/bluez/emulator/phy.c

## Purpose
Implements a lightweight pseudo-physical broadcast bus over UDP for emulator nodes, carrying typed frames with sender IDs.

## Important Symbols / Config
- `BT_PHY_PORT` fixed at `45023`.
- `struct bt_phy_hdr` (id/flags/type/len) prepended to every frame.
- RX/TX sockets: receive bound to broadcast address, TX uses `SO_BROADCAST`.
- Self-filtering by `hdr.id` prevents loopback processing.
- Data APIs: `bt_phy_send`, `bt_phy_send_vector`, `bt_phy_register` callback.

## Dependencies
- `mainloop` FD watches, `util_getrandom` fallback, socket APIs.

## Integration Role
Shared medium used by LE emulator (`le.c`) to emit/observe advertising packets.

## Risks
- Broadcast UDP semantics are lossy and unordered; deterministic tests may need care.
- Fixed port can conflict if multiple independent emulator suites run simultaneously.

## Study Notes
- Header framing and ID filtering are central for understanding cross-instance traffic.
