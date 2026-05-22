# Research: sources/base-system/bluez/doc/iso-protocol.rst

## Purpose
API reference for Linux Bluetooth ISO sockets (`BTPROTO_ISO`) supporting LE Audio unicast (CIG/CIS) and broadcast (BIG/BIS) transport.

## Important symbols/config
- Socket type: `SOCK_SEQPACKET` with `struct sockaddr_iso` and optional broadcast extension (`sockaddr_iso_bc`).
- Security and setup options: `BT_SECURITY`, `BT_DEFER_SETUP`.
- ISO-specific telemetry options:
  - `BT_PKT_STATUS` (`BT_SCM_PKT_STATUS` cmsg)
  - `BT_PKT_SEQNUM` (since Linux 6.17-rc1, `BT_SCM_PKT_SEQNUM`).
- Timestamping support notes:
  - RX software timestamping,
  - TX software timestamps since Linux 6.15,
  - completion timestamp availability depends on controller ISO flow control.
- ioctl support: `SIOCETHTOOL` (`ETHTOOL_GET_TS_INFO`) since Linux 6.16-rc1.

## Dependencies
- Kernel versions with experimental and later ISO support.
- Controller capability for ISO flow-control-dependent completion semantics.
- Standard socket control-message parsing.

## Integration role
Core developer reference for building LE Audio data plane applications and tooling with precise timing/packet-status observability.

## Risks
- Version-gated features require careful runtime probing.
- Several examples imply advanced socket ancillary parsing; misuse can drop critical metadata.
- Experimental maturity caveat at feature introduction.

## Study notes
- Clear split between unicast connect semantics and broadcast bind/connect usage.
- PAST rebinding example is valuable for broadcast assistant/delegator workflows.
