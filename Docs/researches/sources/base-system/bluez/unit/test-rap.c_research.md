# Research: sources/base-system/bluez/unit/test-rap.c

## Purpose
Unit tests for Ranging Service (RAS)/RAP server-side ATT behavior, including service/characteristic discovery, CCCD configuration rules, and notification triggering via injected fake CS HCI subevents.

## Important Symbols / Config
- State: `test_data_ras` holds db/server/client, CCC map, scripted iov list, RAP registration id, and retained `bt_rap *` for injection callback.
- CCC handlers: `gatt_ccc_write_cb`, `gatt_ccc_read_cb`; per-handle state via queue of `ccc_state`.
- In `gatt_ccc_write_cb`, writes to handle `0x0006` with non-zero CCCD may inject `rap_ev_cs_subevent_result` + `cs_step_data` to emulate ranging data production.
- Service setup: `bt_rap_add_db`, `bt_rap_register`, ATT security forced to `BT_ATT_SECURITY_MEDIUM`.
- Extensive scripted ATT flows (`RAS_SR_SGGIT_*`, `RAS_SR_RCO_BV_01_C`, `RAS_SR_RRD_*`, `RAS_SR_SPE_BI_11_C`).
- Commented note: “both notify+indicate (0x0003)” scenario is constrained by current GATT server behavior and test setup.

## Dependencies
- BlueZ shared layers: `att`, `gatt-db`, `gatt-server`, `gatt-client`, `rap`.
- Shared tester + queue/util support.
- GLib runtime and UNIX I/O harness.

## Integration Role
- Provides conformance-style checks for emerging RAS behavior and special procedures (mutual exclusivity error paths, CCCD transitions, reconnect-style sequences).
- Exercises RAP callback surfaces that convert lower-level CS event data into GATT notifications.

## Risks
- Hardcoded attribute handles (e.g., 0x0006/0x0009) couple tests to DB layout; schema changes may break fixtures.
- Fake HCI payload crafting may diverge from real controller event variants.
- Some scenarios are approximated (disconnect simulated by CCCD disable), not full connection lifecycle.

## Study Notes
- Strong reference for expected ATT transcripts and error code `0xFD` handling in mutual exclusivity procedures.
- Useful for tracing RAP notification pipeline from CCCD write to callback-driven event injection.
