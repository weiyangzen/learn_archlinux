# Research: `sources/base-system/bluez/unit/test-gatt.c`

## Purpose
Large-scale BlueZ GATT qualification/regression suite covering ATT/GATT client and server procedures: service/characteristic/descriptor discovery, reads (single/long/multiple/by-type), writes (request/command/signed/long/reliable), notifications/indications, robustness, and database-hash edge handling.

## Important Symbols and Config
- Core harness abstractions:
  - `struct test_data` with `context_type` (`ATT`, `CLIENT`, `SERVER`), scripted PDU list, optional source DB, optional operation step.
  - `struct context` with `bt_att`, `bt_gatt_client/server`, DB pointers, async source IDs.
  - `struct test_step` describing operation trigger + expected ATT error/value.
- Dynamic test declaration macros:
  - `define_test*`, `raw_pdu`, `false_pdu`, and many PDU macro bundles (`SERVICE_DATA_*`, `PRIMARY_DISC_*`, `SMALL_DB_DISCOVERY_PDUS`, etc.).
- Database builders:
  - Generic schema interpreter `make_db(const struct att_handle_spec *spec)`.
  - Specialized fixtures: `make_service_data_1_db`, `make_service_data_2_db`, `make_service_data_3_db`, `make_test_spec_small_db`, `make_test_spec_large_db_1`, `make_test_tail_db`.
- Operation callbacks/steps include:
  - reads: `test_read`, `test_long_read`, `test_read_by_type`, `test_multiple_read`
  - writes: `test_write`, `test_write_without_response`, `test_signed_write`, `test_long_write`, `test_reliable_write`
  - notify/indicate: `test_notification`, `test_server_notification`, `test_indication`, `test_server_indication`
  - discovery helpers: `test_search_primary/included/chars/descs`.
- Security-relevant behavior:
  - Auto-security escalation in `client_ready_cb` for steps expecting success.
  - Signed write key/counter path (`bt_att_set_local_key`, `local_counter`).

## Dependencies
- BlueZ shared ATT/GATT stack headers (`att.h`, `gatt-db.h`, `gatt-client.h`, `gatt-server.h`, helpers/queue/util/tester).
- GLib main loop and IO watch model.
- Local UNIX seqpacket socketpair to emulate peer traffic.

## Integration Role
- Central protocol conformance matrix for BlueZ GATT behavior; combines low-level wire validation with API-level outcomes.
- Verifies DB discovery mirror correctness by matching client-discovered services/chars/descriptors against source DB content.
- Includes robustness regressions (`unknown-request`, `unknown-command`, no-reliable-characteristic flow, tail-handle hash DB case).

## Risks and Gaps
- Extremely fixture-heavy; maintainability risk when ATT/GATT behavior changes, because many scripted PDUs must be updated together.
- Deterministic local transport means race/timing/network-fragmentation classes are largely out of scope.
- Some "auto" tests rely on implicit security retry behavior; fragile if security policy defaults are modified.
- Long constant payload blocks (many `0xff` fixtures) are hard to audit manually and can hide subtle expected-length mistakes.

## Study Notes
- Read this file in layers: harness (`create_context`/`test_handler`), DB construction (`make_db` + specs), then the `main()` test registrations.
- `match_services`/`match_chars`/`match_descs` functions are key to understanding how client-side discovery is validated structurally, not only by raw PDUs.
- Test names map to profile test plan identifiers (`/TP/...`), making this file useful for traceability between implementation and qualification cases.
