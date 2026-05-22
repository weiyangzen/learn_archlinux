# Research: sources/base-system/bluez/doc/l2cap-protocol.rst

## Purpose
Comprehensive Linux L2CAP socket API reference with address schema, Bluetooth-specific socket options, and timestamp/ioctl capabilities.

## Important symbols/config
- Socket API: `socket(PF_BLUETOOTH, SOCK_SEQPACKET, BTPROTO_L2CAP)`.
- `sockaddr_l2` supports either PSM or CID plus `l2_bdaddr_type`.
- SOL_BLUETOOTH options:
  - `BT_SECURITY`, `BT_DEFER_SETUP`, `BT_FLUSHABLE`, `BT_POWER`, `BT_CHANNEL_POLICY`, `BT_PHY`, `BT_MODE`.
- SOL_SOCKET timestamping:
  - RX software timestamps,
  - TX software/completion timestamps since Linux 6.15.
- ioctl `SIOCETHTOOL` support for timestamping capability discovery since Linux 6.16-rc1.

## Dependencies
- Kernel feature level and controller driver capabilities.
- Correct mode/PHY pairing with BR/EDR vs LE transport.

## Integration role
Foundational reference for higher-layer profile implementations and for precise L2CAP performance/telemetry collection.

## Risks
- Feature constants and semantics are kernel-version sensitive.
- Misconfigured defer setup can stall connection completion.
- Timestamp interpretation requires understanding send-vs-completion distinctions.

## Study notes
- Excellent catalog for tuning channel behavior (security, flow control mode, power policy).
- Highlights any-transport extended credit mode (`BT_MODE_EXT_FLOWCTL`).
