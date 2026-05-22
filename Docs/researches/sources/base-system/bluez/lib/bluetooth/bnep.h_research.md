# Research: sources/base-system/bluez/lib/bluetooth/bnep.h

## Purpose
Declares Bluetooth Network Encapsulation Protocol (BNEP) constants, wire structs, and ioctl request structures for PAN (Personal Area Networking) support over Bluetooth.

## Important Symbols / Config
- UUID and service constants: `BNEP_BASE_UUID`, `BNEP_SVC_PANU`, `BNEP_SVC_NAP`, `BNEP_SVC_GN`.
- Packet/control types: `BNEP_GENERAL`, `BNEP_CONTROL`, `BNEP_SETUP_CONN_REQ`, filter commands, and response/status constants.
- L2CAP defaults: `BNEP_MTU`, `BNEP_FLUSH_TO`, `BNEP_CONNECT_TO`, `BNEP_FILTER_TO`, `BNEP_PSM`.
- Wire-format packed structs: `bnep_setup_conn_req`, `bnep_set_filter_req`, `bnep_control_rsp`, `bnep_ext_hdr`.
- Kernel ioctl API: `BNEPCONNADD`, `BNEPCONNDEL`, `BNEPGETCONNLIST`, `BNEPGETCONNINFO`, `BNEPGETSUPPFEAT`.
- Management structs: `bnep_connadd_req`, `bnep_conndel_req`, `bnep_conninfo`, `bnep_connlist_req`.

## Dependencies
- Includes `bluetooth/bluetooth.h` for base Bluetooth types.
- Uses ioctl macros (`_IOW`, `_IOR`) from system headers pulled transitively in typical builds.

## Integration Role
- Public contract between user-space BNEP management tools/daemons and kernel BNEP subsystem.
- Shared constants align control-plane packets and ioctl-based connection lifecycle operations.

## Risks
- Several structs contain variable-length tails (`service[0]`, `list[0]`, `data[0]`); robust bounds checks are mandatory in users.
- `device[16]` fields can truncate interface names if callers assume longer names.
- Legacy networking protocol surface; compatibility expectations may constrain refactors.

## Study Notes
- This header is intentionally declarative and protocol-centric; behavior is implemented elsewhere (kernel and userspace management code).
- Filter-related response codes distinguish unsupported/invalid/security-denied cases, useful for troubleshooting PAN setup failures.
