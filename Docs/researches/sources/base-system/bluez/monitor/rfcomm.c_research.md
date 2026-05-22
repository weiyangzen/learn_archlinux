# Research: `sources/base-system/bluez/monitor/rfcomm.c`

## Purpose
Decodes RFCOMM payloads carried over L2CAP (PSM 0x0003), including frame headers, MCC command channel messages, and common control/data negotiation commands.

## Important symbols/config
- Parsing/bit macros for RFCOMM fields (`GET_LEN8`, `GET_CR`, `GET_PF`, etc.).
- Main entry:
  - `rfcomm_packet(const struct l2cap_frame *frame)`.
- MCC decoders:
  - `mcc_test`, `mcc_msc`, `mcc_rpn`, `mcc_rls`, `mcc_pn`, `mcc_nsc`.
- Tables:
  - `mcc_table[]` for MCC type labels.
  - `rfcomm_table[]` for frame control type labels (SABM/UA/DM/DISC/UIH).

## Dependencies
- `l2cap.h` frame readers, `rfcomm.h` structure constants.
- Packet/display helpers and Bluetooth UUID includes (for consistency with monitor includes).
- Uses `keys.h` include but this module itself does not manipulate key store directly.

## Integration role
Called from `l2cap.c` when resolved PSM is RFCOMM; provides human-readable decode of serial profile/session control traffic.

## Risks
- FCS is parsed and printed but not validated; integrity assessment is partial.
- Several optional/extended fields are TODO or hexdump fallback (e.g., MSC break signals).
- Unknown frame/control types reduce to hexdump quickly, limiting semantic detail.

## Study notes
- Flow is: RFCOMM header parse -> frame type dispatch -> UIH path optionally enters MCC command parsing for DLCI 0.
- Existing helper macros make it straightforward to extend for additional MCC operations.

