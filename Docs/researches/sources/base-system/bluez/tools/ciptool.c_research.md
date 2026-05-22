# Research: sources/base-system/bluez/tools/ciptool.c

## Purpose
Legacy CMTP/CIP command-line controller for discovering, creating, listing, and removing Bluetooth CMTP (Common ISDN Access Profile) connections.

## Important Symbols / Config
- Signal handling via `__io_canceled` for loopback session termination.
- `get_psm()`: SDP query for `CIP_SVCLASS_ID` and L2CAP PSM resolution.
- `do_connect()`: L2CAP socket setup + `CMTPCONNADD` ioctl.
- Commands:
- `show/list` -> `CMTPGETCONNLIST`
- `search/scan` -> inquiry + SDP check + connect
- `connect/create` -> explicit bdaddr connect
- `release/disconnect` -> `CMTPCONNDEL`
- `loopback/test` -> loopback mode with poll/signals

## Dependencies
- BlueZ Bluetooth stack headers (`hci`, `l2cap`, `sdp`, `cmtp`).
- CMTP control socket (`BTPROTO_CMTP`).

## Integration Role
- Niche diagnostics/control utility for CMTP-era devices.
- Demonstrates combined use of inquiry, SDP, and kernel CMTP ioctls.

## Risks
- Uses `exit(1)` from deep command paths; hard to embed/reuse safely.
- Older profile/protocol support may be absent in modern deployments.
- Several static string buffers and legacy parsing patterns.

## Study Notes
- Prefix matching for commands uses first 4 chars; ambiguous custom aliases can collide.
