# Research: sources/base-system/bluez/doc/qualification/gap-pics.rst

## Purpose
This file is a GAP PICS/ICS capability declaration for Bluetooth qualification, mapping BlueZ/system capabilities to TCRL 2023-1 GAP parameters (`GAP.ICS.p40`) across BR/EDR, LE, and dual-mode BR/EDR/LE contexts.

## Important symbols and configuration
- Core structure:
  - Table-driven declarations `TSPC_GAP_*` with selected state (`x` or blank).
  - Extensive conditional logic (`C.n`) expressing mandatory/optional/excluded decisions based on prerequisite ICS bits.
- Major capability selections in this profile:
  - Device class: `TSPC_GAP_0_3` selected (`BR/EDR/LE`).
  - BR/EDR modes and procedures broadly enabled (discoverable/connectable/bonding/establishment).
  - LE role set enabled via BR/EDR/LE role table (`TSPC_GAP_38_1..38_4` selected for Broadcaster/Observer/Peripheral/Central).
  - Security posture includes LE security mode 1 and 2 support, authenticated/unauthenticated pairing paths, Secure Connections Only mode selections.
  - Many newer or optional features (CIS/BIS, periodic advertising variants, PHY/data-length advanced branches) are left unselected due to optionality or core-version exclusions.
- Explicit implementation note:
  - `TSPC_GAP_21_9` (Connection Parameter Request procedure) is conditionally selected and includes a controller feature-bit verification workflow using `bluetoothctl`/HCI command `0x2003`.

## Dependencies
- Bluetooth SIG qualification model: SUM ICS, GAP/LL/SM/LMP/BB inter-table dependencies.
- Controller feature support for specific LE procedures.
- BlueZ host behavior and controller firmware consistency.
- Underlying Core spec version gates (v4.2/v5.x conditionals are pervasive).

## Integration role
- Acts as the canonical capability contract used by PTS to derive applicable GAP test cases.
- Connects product feature decisions to qualification scope, excluding non-supported procedures by construction.
- Enables repeatable qualification by encoding both chosen features and rationale constraints (`C.n` conditions).

## Risks and caveats
- High maintenance risk: any controller/stack capability change requires synchronized updates across many dependent rows.
- Mis-set conditionally selected fields (for example `GAP_21_9`) can produce false failures in conformance runs.
- Blank fields may represent either deliberate exclusion or unavailable implementation; review discipline is required to avoid ambiguity.
- Core-version migration can invalidate current exclusion logic and unexpectedly expand required test coverage.

## Study notes
- The file is effectively a large boolean dependency graph; understanding prerequisite chains is more important than individual row values.
- LE Peripheral/Central sections (Tables 18-37b) encode most operational complexity: discovery/connection/security/privacy + SM requirements.
- BR/EDR/LE interoperability is explicitly represented in security derivation and simultaneous transport tables (41/43/44/45).
- This document should be treated as a compliance input artifact, not runtime documentation.
