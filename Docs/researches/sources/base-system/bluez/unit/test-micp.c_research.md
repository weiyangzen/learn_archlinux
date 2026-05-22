# Research: sources/base-system/bluez/unit/test-micp.c

## Purpose
Covers Microphone Control Service (MICS, server side) and Microphone Control Profile (MICP, client side) ATT/GATT procedures using scripted ATT frame exchanges.

## Important Symbols / Config
- Data carriers: `struct test_data_mics`, `struct test_data_micp`, `struct ccc_state`, `struct notify`.
- Registration macros: `define_test_mics(...)` and `define_test_micp(...)` allocate static test data and register with `tester_add`.
- Setup/teardown: `test_setup` (client discovery bootstrap), `test_teardown_mics`, `test_teardown_micp`.
- Server callbacks: `gatt_ccc_read_cb`, `gatt_notify_cb`; CCC state persisted in `queue`.
- Client flow: `test_client` -> `bt_micp_new` -> `bt_micp_attach`; ready callback triggers write via `micp_write_value`.
- Large macro fixture catalog (`ATT_EXCHANGE_MTU`, discovery/read/write sequences, negative cases).
- Notable comment: BI-02-C test intentionally disabled unless default mute-state code is changed in shared MICP implementation.

## Dependencies
- BlueZ shared ATT/GATT stack: `att`, `gatt-db`, `gatt-server`, `gatt-helpers`, `micp`.
- Shared test infrastructure: `src/shared/tester.h`, `tester_setup_io` scripted I/O model.
- GLib and queue utilities.

## Integration Role
- Provides protocol-conformance oriented test scripts for MICS/MICP control and discovery behavior.
- Bridges client and server roles within unit-level socket-backed harnesses.
- Validates mute characteristic writes, CCC configuration, and expected ATT error codes.

## Risks
- Contains suspicious fixture bytes (`0x013`, `0x01, ... 0x013`) in some macros; likely typo-prone and easy to misread.
- Several `printf` debug paths instead of assertions for some write failures reduce strictness.
- Disabled BI-02-C indicates dependency on implementation default state, reducing out-of-box coverage completeness.

## Study Notes
- Good ATT transcript library for MICS-related procedures.
- Compare enabled vs commented-out tests to identify behavior that currently diverges from spec assumptions.
