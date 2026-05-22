# Research: `sources/base-system/bluez/unit/test-gmap.c`

## Purpose
Bluetooth GMAP (Gaming Audio) conformance-style test suite for both client and server behaviors, validating role/features characteristic discovery and read semantics, including RFU-bit tolerance and role transition edge cases.

## Important Symbols and Config
- Test configuration model:
  - `struct test_config` (`role`, `old_role`, `features`, setup transcript vectors)
  - `struct test_data` (db/server/client/gmap handles + I/O vectors)
- Protocol transcript macros encode scripted ATT exchanges:
  - Setup/discovery: `GMAS_MTU_FEAT`, `GMAS_PRIMARY_SERVICE`, `GMAS_FIND_CHRC`, `GMAS_SETUP`
  - Read operations: `READ_ROLE`, `READ_FEAT`, `CGGIT_*`, `SGGIT_*`
- Roles/features validated: `UGG`, `UGT`, `BGS`, `BGR` plus RFU bit masking behavior.
- Harness flow:
  - `test_setup` + `test_client` for client attach (`bt_gmap_attach`).
  - `test_setup_server` + `test_server` for server-side db publication (`bt_gmap_add_db`).

## Dependencies
- Shared BlueZ stack pieces: `bt_att`, `gatt_db`, `bt_gatt_client`, `bt_gatt_server`, `bt_gmap`.
- Shared tester/io framework (`src/shared/tester.h`, `tester_setup_io`, `tester_io_send`).
- ATT/GATT UUID and utility helpers.

## Integration Role
- Acts as profile-specific verification for newly introduced GMAP support (file copyright year 2025).
- Couples protocol transcripts with actual client/server object behavior, bridging parser and profile-layer logic.

## Risks and Gaps
- Scripted transcript approach is deterministic but may miss timing-sensitive interactions.
- Validates selected feature combinations; exhaustive permutation of role-feature constraints is not present.
- Relies on fixed handle offsets in setup macros; future DB layout changes may require coordinated fixture updates.

## Study Notes
- `cfg_read_ugg_change` and `cfg_read_ugg_re_add` target practical regression points: role re-add and role change transitions.
- `client_ready_cb` is the decisive verification point for decoded GMAP role/features.
