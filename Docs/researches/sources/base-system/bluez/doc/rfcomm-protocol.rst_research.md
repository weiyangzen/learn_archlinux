# File Research: sources/base-system/bluez/doc/rfcomm-protocol.rst

## Purpose
Protocol-level manpage describing Linux RFCOMM sockets (`BTPROTO_RFCOMM`), addressing, and socket options.

## Important Symbols / Config
- Address struct: `sockaddr_rc` (`rc_bdaddr`, `rc_channel`).
- Key `SOL_BLUETOOTH` options: `BT_SECURITY`, `BT_DEFER_SETUP`, `BT_FLUSHABLE`, `BT_CHANNEL_POLICY`, `BT_PHY`.
- Includes code examples for setup and deferred authorization flow.

## Dependencies
- Requires kernel Bluetooth stack and headers (`bluetooth/rfcomm.h`).
- Linked conceptually to `rctest(1)` and generic `socket(7)` behavior.

## Integration Role
Reference for low-level RFCOMM application development and security/authorization tuning.

## Risks
- Kernel-version-gated options can be missing on older/newer distro kernels.
- Doc includes a likely typo in policy table label (`BREDR_PREFERRED` duplicated for value 2).

## Study Notes
- Defer-setup flow is crucial for user-space authorization integration.
