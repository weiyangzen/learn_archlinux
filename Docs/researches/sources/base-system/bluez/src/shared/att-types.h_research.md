# Research: `sources/base-system/bluez/src/shared/att-types.h`

## Purpose
Central ATT/GATT protocol constants header for BlueZ shared and higher-level components. Defines transport IDs, MTU bounds, opcodes, error codes, permissions, and common packed ATT PDU structs.

## Important Symbols / Configuration
- Transport and MTU: `BT_ATT_CID`, `BT_ATT_PSM`, `BT_ATT_EATT_PSM`, `BT_ATT_DEFAULT_LE_MTU`, `BT_ATT_MAX_LE_MTU`.
- Security levels: `BT_ATT_SECURITY_*`.
- Link types: `BT_ATT_BREDR`, `BT_ATT_LE`, `BT_ATT_EATT`, `BT_ATT_LOCAL`.
- ATT opcodes: `BT_ATT_OP_*` request/response/cmd/notify/indicate set.
- Error codes: `BT_ATT_ERROR_*` + profile/common service errors (`0xfc..0xff`).
- Permission bitfields: `BT_ATT_PERM_*` masks and helpers.
- GATT characteristic property constants.
- `struct bt_att_pdu_error_rsp` packed PDU struct.

## Dependencies
- Only basic stdint + `__packed` macro fallback.

## Integration Role
- Shared protocol vocabulary included throughout ATT, GATT client/server, profiles, monitor, and tooling code.
- Prevents opcode/error/permission drift across modules.

## Risks / Observations
- Contains TODO note that packed PDU struct coverage is incomplete for all opcodes.
- Consumers must still enforce semantic validation; constants alone do not prevent malformed usage.

## Study Notes
- This header is the canonical place for ATT-level constants used by `att.c`, `gatt-server.c`, `gatt-client.c`, and profile modules.
