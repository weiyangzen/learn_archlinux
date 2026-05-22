# Research: sources/base-system/bluez/lib/bluetooth/l2cap.h

## Purpose
Defines L2CAP socket ABI, option flags, protocol command constants, feature bits, and wire-level packed structures.

## Important Symbols and Config
- Socket defaults/options: `L2CAP_DEFAULT_MTU`, `L2CAP_OPTIONS`, `struct l2cap_options`, `L2CAP_LM_*` flags.
- Address and conn info: `sockaddr_l2`, `l2cap_conninfo`.
- Command codes: `L2CAP_CONN_REQ/RSP`, `CONF_REQ/RSP`, `MOVE_*`, etc.
- Feature mask bits: `L2CAP_FEAT_*` and fixed channel IDs `L2CAP_FC_*`.
- Packed headers/payload structs and size macros: `l2cap_hdr`, `l2cap_cmd_hdr`, `*_SIZE` constants.
- Mode values: basic/retrans/flow/ERTM/streaming plus LE flow control and ECRED.

## Dependencies
- Depends on socket API and BlueZ address types.
- Consumed by low-level protocol handlers and utilities that serialize/parse L2CAP signaling.

## Integration Role
- Foundational classic Bluetooth transport layer under RFCOMM, SDP, AVDTP, etc.
- Used both for userspace socket configuration and explicit signaling message interpretation.

## Risks
- Packed structs + endianness require exact read/write discipline.
- Zero-length array members (`data[0]`) require careful bounds checks.
- Mixed classic and LE mode constants increase misuse risk if profile assumptions are wrong.

## Study Notes
- This file is mostly protocol grammar; behavior comes from kernel and userspace state machines built on it.
