# Research: sources/base-system/bluez/unit/test-vcp.c

## Purpose
`test-vcp.c` is a large scripted ATT/GATT test suite for VCP-related services, explicitly covering VOCS (Volume Offset Control Service) and AICS (Audio Input Control Service) server-side behavior.

## Important Symbols and Config
- `struct test_data`: GATT DB/server plus CCC state queue and scripted ATT frames.
- CCC handling:
- `struct ccc_state`, `find_ccc_state`, `get_ccc_state` track per-descriptor CCC values.
- `gatt_ccc_read_cb`, `gatt_notify_cb` provide CCC read and notification send behavior.
- Setup/teardown:
- `test_server` builds ATT endpoint, registers CCC callbacks, adds VCP DB (`bt_vcp_add_db`), registers VCP callbacks (`bt_vcp_register`), and runs scripted I/O.
- `test_teardown` unrefs server/db/queue and unregisters VCP instance.
- Macro inventory:
- Discovery/exchange fixtures (`VCS_EXCHANGE_MTU`, primary/secondary services, include/characteristic/descriptor discovery).
- AICS read/control-point fixtures, including invalid-counter/opcode/range and notification checks.
- VOCS read/control-point fixtures, including invalid-counter/opcode/range and notifications.
- Two very large loop fixtures simulate exhaustive change-counter progression:
- `AICS_CP_WR_GAIN_SETTING_255_LOOP`
- `VOCS_SR_CP_BV_01_C` (multi-hundred scripted write/notify sequence)
- Test registration functions:
- `test_vocs_unit_testcases()` and `test_aics_unit_testcases()` add named conformance-style test IDs.
- Several AICS tests are intentionally commented out with rationale about required initial state mutations in `src/shared/vcp.c`.

## Dependencies
- BlueZ shared stack: `att`, `gatt-db`, `gatt-server`, `vcp`, `queue`, `util`, tester framework.
- GLib assertions/eventing; socket-backed test I/O via BlueZ tester helpers.

## Integration Role
- Conformance-oriented regression harness for VCP/VOCS/AICS attribute behavior at ATT packet level.
- Encodes expected protocol transcripts for discovery, reads, writes, CCC enablement, control-point semantics, and notifications.
- Documents known dependency on default profile state in `src/shared/vcp.c` for some cases.

## Risks
- Extremely large hand-written fixture macros are brittle and hard to review; typo risk is high (e.g., occasional unusual literals like `0x011`, `0x000`, `00`).
- Tight coupling to attribute handles/order and default initial states means implementation refactors can trigger broad failures.
- Several spec tests disabled in-source; suite coverage is intentionally incomplete without code-state manipulation.
- Maintenance burden is high: updates require synchronized edits across long scripted sequences.

## Study Notes
- Use this file as protocol transcript reference rather than algorithmic logic reference.
- For debugging failures, first map failing test case name to its macro bundle near `AICS_SR_*` / `VOCS_SR_*` definitions.
- Comments around disabled tests clearly state prerequisite state changes in `src/shared/vcp.c`.
