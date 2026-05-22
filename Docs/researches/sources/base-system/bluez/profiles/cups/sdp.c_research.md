# Research: sources/base-system/bluez/profiles/cups/sdp.c

## Purpose
Service Discovery Protocol helper module that resolves Bluetooth print transport endpoints for HCRP and SPP.

## Important symbols/config
- `sdp_search_hcrp(...)`:
  - searches `HCR_PRINT_SVCLASS_ID`.
  - reads `SDP_ATTR_PROTO_DESC_LIST` for control L2CAP PSM.
  - reads `SDP_ATTR_ADD_PROTO_DESC_LIST` for data L2CAP PSM.
  - success requires both control and data PSM.
- `sdp_search_spp(...)`:
  - searches `SERIAL_PORT_SVCLASS_ID`.
  - resolves RFCOMM channel from `SDP_ATTR_PROTO_DESC_LIST`.

## Dependencies
- BlueZ SDP libs (`sdp_service_search_attr_req`, `sdp_get_access_protos`, `sdp_get_add_access_protos`, `sdp_get_proto_port`).
- Types/prototypes aligned with `cups.h` and used by `main.c`.

## Integration role
`main.c` uses these functions after `sdp_connect(...)` to decide transport parameters before entering the print path. HCRP lookup supports two-channel L2CAP setup; SPP lookup supports single RFCOMM channel fallback.

## Risks
- No cleanup of allocated SDP lists/records is visible (`srch`, `attrs`, `rsp`, `protos`), relying on library behavior and potentially leaking in repeated attempts.
- First acceptable record is used; no ranking by service attributes or reliability.
- Return contract is coarse (`0`/`-1`) with little diagnostic detail for higher layers.

## Study notes
- HCRP discovery depends on both primary and additional protocol descriptor lists; missing additional list forces fallback.
- This module is intentionally thin and delegates retry policy to `main.c`.
