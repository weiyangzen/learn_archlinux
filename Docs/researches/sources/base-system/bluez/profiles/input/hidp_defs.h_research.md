# Research: sources/base-system/bluez/profiles/input/hidp_defs.h

## Purpose
Defines HIDP protocol constants used by userspace HIDP parsing/sending logic.

## Important Symbols
- Header masks: `HIDP_HEADER_TRANS_MASK`, `HIDP_HEADER_PARAM_MASK`.
- Transaction classes: handshake/control/get/set report/protocol/idle/data.
- Handshake status codes: success + multiple error codes (including `HIDP_HSHK_ERR_FATAL`).
- Control op params: including `HIDP_CTRL_VIRTUAL_CABLE_UNPLUG`.
- Report data type constants: input/output/feature/other.
- Internal flag bits used in `hidp_connadd_req.flags`: `HIDP_VIRTUAL_CABLE_UNPLUG`, `HIDP_BOOT_PROTOCOL_MODE`, etc.

## Dependencies
- Pure macro header; consumed mainly by `device.c` message handlers.

## Integration Role
Protocol vocabulary layer: ensures consistent bit-level behavior across HIDP read/write path.

## Risks
- Incorrect use of masks or constants in callers yields silent protocol mismatch and difficult-to-debug device behavior.
- Some constants are legacy/kernel-interface oriented; misuse outside expected contexts can break compatibility.

## Study Notes
- Cross-check these constants with branch logic in `hidp_recv_ctrl_message` and send paths to understand exact on-wire transitions.
