# Research: sources/base-system/bluez/lib/bluetooth/cmtp.h

## Purpose
Defines CMTP (CAPI Message Transport Protocol) defaults and ioctl-facing structures for Bluetooth CAPI-over-RFCOMM style transport management.

## Important Symbols / Config
- MTU defaults: `CMTP_MINIMUM_MTU`, `CMTP_DEFAULT_MTU`.
- Ioctl operations: `CMTPCONNADD`, `CMTPCONNDEL`, `CMTPGETCONNLIST`, `CMTPGETCONNINFO`.
- Flag constant: `CMTP_LOOPBACK`.
- Connection management structs: `cmtp_connadd_req`, `cmtp_conndel_req`, `cmtp_conninfo`, `cmtp_connlist_req`.

## Dependencies
- Uses `bdaddr_t` and fixed-size integer types from surrounding BlueZ include graph.
- Depends on ioctl macro availability (`_IOW`, `_IOR`) through system headers in build context.

## Integration Role
- Thin public ABI for tools/services coordinating CMTP connections with the kernel CMTP component.
- Serves as protocol-control metadata; no runtime behavior is implemented in this header.

## Risks
- Pointer field in `cmtp_connlist_req` requires careful user/kernel boundary handling in callers.
- Legacy protocol area (CMTP/CAPI use cases are niche), so testing coverage may be limited in modern stacks.

## Study Notes
- Small header with stable contract semantics; primary maintenance burden is ABI compatibility rather than logic complexity.
