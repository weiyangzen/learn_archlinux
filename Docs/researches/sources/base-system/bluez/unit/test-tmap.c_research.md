# Research: sources/base-system/bluez/unit/test-tmap.c

## Purpose
`test-tmap.c` is a BlueZ unit/integration-style ATT script test for the Telephony and Media Audio Profile (TMAP). It validates both TMAP server behavior (`bt_tmap_add_db`) and client behavior (`bt_tmap_attach`) against scripted GATT/ATT exchanges.

## Important Symbols and Config
- `struct test_config { role, old_role }`: per-test role setup, including re-add flow (`old_role -> 0 -> role`).
- `struct test_data`: test harness state (`gatt_db`, server/client objects, `bt_tmap`, scripted `iovec`).
- `define_test(...)`: builds immutable per-case scripted I/O vectors and registers with `tester_add`.
- Setup fixtures/macros:
- `TMAS_*` macros encode discovery and characteristic read protocol exchanges.
- `READ_ROLE(...)`, `CGGIT_CHA`, `SGGIT_CHA` encode role read validations.
- Primary callbacks:
- `test_setup_server`, `test_server`: run server-side ATT interaction.
- `test_setup`, `test_client`, `client_ready_cb`: attach TMAP client, assert discovered role bits.

## Dependencies
- BlueZ shared stack: `att`, `gatt-db`, `gatt-client`, `gatt-server`, `tmap`, `io`, `queue`, `util`.
- GLib assertions and BlueZ tester framework (`tester_init`, `tester_add`, `tester_run`).

## Integration Role
- Acts as protocol-level regression coverage for TMAP role exposure and discovery.
- Covers both client and server directions with deterministic ATT scripts, including RFU-bit handling and role re-add scenario (`TMAP/SR/SGGIT/CHA/BLUEZ-01-C`).

## Risks
- Heavy reliance on hard-coded handle/value expectations; changes in DB layout or characteristic ordering can break tests.
- Uses static `test_data` in macro registration; safe for tester pattern here, but sensitive if framework semantics change.
- RFU test (`CGGIT_CHA_RFU`) verifies ignore behavior indirectly through final role comparison; may miss nuanced parsing regressions.

## Study Notes
- Good entry point for understanding BlueZ’s scripted ATT unit style.
- Useful references: `bt_tmap_set_role`, `bt_tmap_get_role`, and how GATT client readiness drives profile attach assertions.
- Test matrix is concise: client role read and server characteristic exposure are the core focus.
