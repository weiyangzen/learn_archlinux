# Research: sources/base-system/bluez/lib/bluetooth/rfcomm.h

## Purpose
RFCOMM userspace ABI definitions for socket addressing, link-mode options, and RFCOMM TTY device ioctls.

## Important Symbols and Config
- Defaults/constants: `RFCOMM_DEFAULT_MTU`, `RFCOMM_PSM`.
- Address struct: `sockaddr_rc`.
- Connection metadata: `rfcomm_conninfo` via `RFCOMM_CONNINFO` socket option.
- Link mode flags: `RFCOMM_LM_*`.
- TTY ioctl set: `RFCOMMCREATEDEV`, `RFCOMMRELEASEDEV`, `RFCOMMGETDEVLIST`, `RFCOMMGETDEVINFO`.
- Device structs: `rfcomm_dev_req`, `rfcomm_dev_info`, `rfcomm_dev_list_req` and flag indices (`RFCOMM_REUSE_DLC`, etc.).

## Dependencies
- Depends on generic socket APIs and BlueZ base address types.

## Integration Role
- Supports serial-port profile style channels and optional `/dev/rfcomm*` integration.
- Used by tools that provision virtual serial links over Bluetooth.

## Risks
- TTY ioctl path is legacy-prone and kernel-interface dependent.
- Flag semantics encoded as bit positions can be misused without helper macros.

## Study Notes
- Compact ABI header; almost all behavior is in kernel RFCOMM stack and userspace management tools.
