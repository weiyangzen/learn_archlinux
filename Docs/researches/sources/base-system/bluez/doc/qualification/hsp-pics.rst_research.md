# Research: sources/base-system/bluez/doc/qualification/hsp-pics.rst

## Purpose
This file provides HSP (Headset Profile) ICS/PICS selections (TCRL 2023-1, `HSP.ICS.p6`) defining supported roles/features and conditional requirements.

## Important symbols/config
- Version and role choices:
  - HSP v1.2 selected (`TSPC_HSP_0_2`), v1.1 not selected.
  - Audio Gateway role selected (`TSPC_HSP_1_1`), Headset role unselected.
- AG feature selections include:
  - Incoming connection establishment (`2_1`), release from HS (`2_5`), transfer AG<->HS (`2_7`, `2_8`), detach/page handling (`2_15`).
  - GAP/SDP/RFCOMM mandatory entries selected (`2a_1`, `2b_1`, `2b_2`, `2c_1`).
- HS-side tables are present but unselected, preserving condition logic for potential future support.
- Errata row (`TSPC_HSP_4_1`) unselected; notes link to in-band ring vs `RING` mutual-exclusion condition.

## Dependencies
- HSP AT command semantics and SCO/audio signaling behavior.
- GAP inquiry, SDP descriptors, and RFCOMM TS 07.10 support.

## Integration role
- Defines HSP conformance claims for AG-only BlueZ profile scope.
- Inputs qualification planning by narrowing applicable PTS scenarios.

## Risks
- AG-only scope leaves HS interoperability paths unverified by declaration.
- Conditional constraints around ring/in-band-ring and version-dependent release behavior can be misapplied.

## Study notes
- Clear profile declaration file with extensive `C.x` criteria documentation.
- Quick metrics: 44 `TSPC_` rows, 11 selected.
