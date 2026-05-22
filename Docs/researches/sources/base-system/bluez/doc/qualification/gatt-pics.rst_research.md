# Research: sources/base-system/bluez/doc/qualification/gatt-pics.rst

## Purpose
This file declares GATT qualification capabilities (`GATT.ICS.p17`, TCRL 2023-1) for client/server roles, ATT transport variants, and supported procedures/features used to scope GATT/ATT conformance testing.

## Important symbols and configuration
- Role and transport baseline:
  - `TSPC_GATT_1_1` and `TSPC_GATT_1_2` selected (both client and server).
  - LE transports selected (`GATT_1a_1`, `GATT_1a_3`), BR/EDR transports not selected.
  - Unenhanced ATT over LE selected (`GATT_2_2`); EATT over LE/BR not selected (`GATT_2_3a`, `2_3b` blank).
- Client feature pattern (Table 3):
  - Core discovery/read/write/notify/indicate flows selected.
  - Descriptor discovery (`3_7`), read multiple (`3_11`), signed write (`3_13`), robust caching/database-hash/client-supported-features, and variable-length multi-read/notification features are unselected.
- Server feature pattern (Table 4):
  - Most baseline mandatory discovery/read/write/notification behaviors selected.
  - Signed write, configured broadcast, database hash/client supported features, aggregate format, and variable-length multi-notification branches unselected.
- ATT requirement tables (9 and 10) align with selected GATT features and keep optional advanced request types mostly unselected.

## Dependencies
- GAP security dependencies (Table 7 references LE security/auth/authz requirements).
- Core version gating for features like robust caching, database hash, EATT-era behaviors, variable-length multi-notifications.
- ATT procedure availability is conditionally tied to GATT feature toggles (explicit `C.n` chains).

## Integration role
- Defines the exact qualification surface for BlueZ GATT over LE in this profile.
- Serves as PTS applicability input, ensuring only selected procedures/features are expected in testing.
- Provides consistency checks between high-level GATT features and low-level ATT opcodes/procedures.

## Risks and caveats
- Because both client and server are enabled, any capability drift can affect two test planes simultaneously.
- If EATT is introduced later, many currently excluded conditions become active and test scope expands substantially.
- Unselected robustness features (robust caching/database hash/client features) may limit interoperability expectations with newer peers.
- BR/EDR GATT paths are intentionally out-of-scope here; mixed-transport assumptions in external tests can create false negatives.

## Study notes
- The document is an ICS/PICS matrix, not an implementation guide.
- Most complexity comes from conditional clauses, not raw selected flags.
- LE-first profile with conservative advanced-feature posture is consistent across transport, feature, and ATT requirement tables.
- Useful cross-check when triaging PTS failures: verify whether the failing case is actually in-scope per selected `TSPC_GATT_*` rows.
