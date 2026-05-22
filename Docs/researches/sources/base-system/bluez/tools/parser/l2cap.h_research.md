# Research: sources/base-system/bluez/tools/parser/l2cap.h

## Purpose
`l2cap.h` defines constants, bit masks, and packed structs used by `l2cap.c` for signaling/data parsing.

## Important symbols and config
- Command opcodes: `L2CAP_*` (reject/connect/config/disconnect/info/create/move).
- Feature flags: `L2CAP_FEAT_*`, fixed channel flags `L2CAP_FC_*`.
- Control-field masks/shifts for normal and extended control words (`L2CAP_CTRL_*`, `L2CAP_EXT_CTRL_*`).
- Supervisory/SAR enums: `L2CAP_SUPER_*`, `L2CAP_SAR_*`.
- Packed wire structs + sizes: `l2cap_hdr`, `l2cap_cmd_hdr`, `l2cap_conn_*`, `l2cap_conf_*`, `l2cap_info_*`, `l2cap_move_*` and `*_SIZE` macros.

## Dependencies
- Included by `l2cap.c`; indirectly affects all parsers routed through L2CAP.

## Integration role
Header contract for L2CAP wire interpretation. Any mismatch here directly impacts runtime decode correctness in `l2cap.c`.

## Risks
- Relies on packed struct layout and endian conversions in callers.
- Adding new command definitions without corresponding parser changes can create decode gaps.

## Study notes
- `*_SIZE` macros are used heavily for pointer advancement and boundary logic.
- Extended control masks indicate support for enhanced retransmission/extended window features.
