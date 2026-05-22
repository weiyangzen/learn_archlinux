# Research: sources/base-system/bluez/src/shared/mcs.h

## Purpose
Constant and wire-structure definitions for Media Control Service protocol semantics.

## Important symbols/config
- `struct bt_mcs_cp_rsp` control point response payload.
- Media state constants (`BT_MCS_STATE_*`), playing order enums, supported-bit masks.
- Control point opcodes (`BT_MCS_CMD_*`) and supported masks (`*_SUPPORTED`).
- Special unavailable values for duration/position.

## Dependencies
- Used by `mcp.c` and any caller constructing/parsing MCS payloads.

## Integration role
Shared protocol truth source for both server and client logic.

## Risks
- Bitmask/opcode mismatches would silently break interoperability; requires strict spec alignment.

## Study notes
- Header is intentionally data-only and compile-time oriented.
