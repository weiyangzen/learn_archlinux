# Research: sources/base-system/bluez/doc/qualification/gavdp-pics.rst

## Purpose
This file declares GAVDP ICS/PICS capability selections for qualification scope, aligned with TCRL 2023-1 (`GAVDP.ICS.1.3.2ed3`).

## Important symbols/config
- Version selections:
  - `TSPC_GAVDP_2a_3` and `TSPC_GAVDP_3a_3`: GAVDP 1.3 selected for Initiator and Acceptor.
- Role selections:
  - `TSPC_GAVDP_1_1` Initiator selected.
  - `TSPC_GAVDP_1_2` Acceptor selected.
  - `TSPC_GAVDP_1_3` Delay Reporting Initiator selected.
  - `TSPC_GAVDP_1_4` Delay Reporting Acceptor not selected.
- Procedure coverage:
  - Initiator and Acceptor GAVDP procedures mostly selected for core connect/stream/suspend/abort/release.
  - AVDTP command/response procedure blocks (Tables 4/5) are fully selected for mandatory entries.

## Dependencies
- Bluetooth SIG TCRL interpretation and ICS semantics (`M`, `O`, `C.x`).
- AVDTP behavior is an explicit dependency for this profile mapping.

## Integration role
- Defines declared feature envelope for later PTS case applicability.
- Serves as the “what we claim to support” contract that should match `gavdp-pts.rst` pass evidence.

## Risks
- Delay reporting asymmetry (initiator selected, acceptor not) can surprise interoperability assumptions.
- Any implementation drift from selected mandatory procedures can invalidate ICS conformance.

## Study notes
- Table-driven ICS file; no executable logic.
- Selections indicate dual-role support (initiator+acceptor) with conservative optional feature coverage.
- Quick metrics: 39 `TSPC_` rows, 32 selected (`x`).
