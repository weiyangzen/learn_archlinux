# Research: `sources/base-system/bluez/doc/qualification/iopt-pics.rst`

## Purpose
Defines the Interoperability Test Suite (IOPT) capability declaration used for qualification selection.

## Important symbols/config
- Declared profile: `TCRL 2023-1`.
- Mandatory selection: `TSPC_IOPT_1_1` (Interoperability).
- Transport configuration selected simultaneously:
  - `TSPC_IOPT_2_1` BR/EDR
  - `TSPC_IOPT_2_2` LE
  - `TSPC_IOPT_2_3` BR/EDR/LE
- Constraint notes codify when combined-transport claims become mandatory.

## Dependencies
- Depends on TCRL interpretation and broader SUM/ICS transport support claims.

## Integration role
Serves as the formal PICS/ICS-side declaration that gates which IOPT PTS cases are expected and valid for this device profile.

## Risks
- Any mismatch between this declaration and real feature support can invalidate certification runs.
- Dual-transport + combined-transport selection raises interoperability surface and test burden.

## Study notes
- Short file but high impact: it is a capability contract, not runtime behavior.
