# Research: `sources/base-system/bluez/src/shared/ascs.h`

## Purpose
Defines shared constants and packed wire structs for ASCS (Audio Stream Control Service) command/response and ASE status payloads used by BlueZ BAP audio stack.

## Important Symbols / Configuration
- Response codes: `BT_ASCS_RSP_*`.
- Response reasons: `BT_ASCS_REASON_*`.
- QoS flags: packing/framing constants.
- ASE state constants: `BT_ASCS_ASE_STATE_*`.
- Packed protocol structs:
  - control point response: `bt_ascs_cp_rsp`, `bt_ascs_ase_rsp`
  - ASE status families: `bt_ascs_ase_status_*`
  - operation payloads: `bt_ascs_config`, `bt_ascs_qos`, `bt_ascs_metadata`, etc.
- Operation opcodes: `BT_ASCS_CONFIG` through `BT_ASCS_RELEASE`.

## Dependencies
- Relies on BAP common definitions (`struct bt_bap_codec`, `struct bt_ltv`) from shared audio headers.
- Uses `__packed` wire-layout style for ATT characteristic payload mapping.

## Integration Role
- Included by `src/shared/bap.c`; this header is the protocol contract for server/client ASE state transitions and control point decoding/encoding.

## Risks / Observations
- Zero-length array members (`foo[0]`) require careful bounds management by callers.
- Protocol correctness depends on exact packing and endianness handling in consuming code.

## Study Notes
- Maps directly to Bluetooth LE Audio ASCS tables, so field names align tightly with spec terminology (ASE, QoS, metadata, CIG/CIS).
