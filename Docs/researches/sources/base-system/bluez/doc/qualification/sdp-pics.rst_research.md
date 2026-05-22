# Research: `sources/base-system/bluez/doc/qualification/sdp-pics.rst`

## Purpose
Declares Service Discovery Protocol (SDP) ICS capabilities for both server and client roles.

## Important symbols/config
- Roles selected: both server (`TSPC_SDP_1b_1`) and client (`TSPC_SDP_1b_2`).
- UUID support selected for all sizes: 16/32/128-bit (`1_1..1_3`).
- Mandatory request/response/error flows selected for:
  - Service Search (`2_1`, `3_1`)
  - Service Attribute (`4_1`, `5_1`)
  - Service Search Attribute (`6_1`, `7_1`)
- Continuation-state options (`2_2`, `4_2`, `6_2`) not selected.
- AdditionalProtocolDescriptorList response handling selected in request tables (`4_3`, `6_3`), while attribute presence flag (`9_17`) remains unselected.
- Attribute presence selections emphasize key records (`9_2`, `9_9`, `9_10`, `9_14`, `9_18`, `9_19`).

## Dependencies
- SDP database representation in BlueZ and correct PDU encoding/decoding.
- Condition rules around server role prerequisites.

## Integration role
Defines the SDP capability envelope against which SDP PTS results are interpreted.

## Risks
- Partial optional-attribute selection can cause interoperability assumptions if peers expect richer attribute sets.
- Dual-role declaration requires server and client behavior consistency.

## Study notes
- This is a capability-focused file; pair with `sdp-pts.rst` for execution evidence.
