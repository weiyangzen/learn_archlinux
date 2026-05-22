# File Research: sources/base-system/bluez/doc/sco-protocol.rst

## Purpose
Protocol manpage for SCO/eSCO socket transport (`BTPROTO_SCO`) including Bluetooth-specific socket options.

## Important Symbols / Config
- Address struct: `sockaddr_sco`.
- `SOL_BLUETOOTH` options: `BT_SECURITY`, `BT_DEFER_SETUP`, `BT_VOICE`, `BT_PKT_STATUS`, read-only `BT_PHY`, `BT_CODEC` offload.
- `SOL_SOCKET` timestamping section details RX/TX timestamp support and kernel constraints.

## Dependencies
- Depends on kernel Bluetooth audio transport support and controller capabilities.
- References controller flow-control behavior for completion timestamps.

## Integration Role
Low-level reference for voice/audio transport applications and diagnostics using SCO sockets.

## Risks
- Option support is highly kernel-version dependent (noted throughout).
- Example code has minor naming inconsistencies (`codec` vs `codecs`) that need correction before use.

## Study Notes
- `BT_PKT_STATUS` CMSG support is key for handling degraded/recovered audio packet conditions.
