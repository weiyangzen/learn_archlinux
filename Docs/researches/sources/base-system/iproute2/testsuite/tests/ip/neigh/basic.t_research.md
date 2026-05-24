# Research: sources/base-system/iproute2/testsuite/tests/ip/neigh/basic.t

Source group: `group-003365-231a9c707278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/testsuite/tests/ip/neigh/basic.t`

### Purpose
Smoke test for `ip neigh` basic neighbor-table operations: add neighbor entry, list entries, and retrieve a specific entry (including JSON output).

### Important symbols / configuration
- `. lib/generic.sh`: pulls in shared test harness utilities.
- `ts_log`: test-suite logging wrapper.
- `rand_dev`: generates a unique temporary device name.
- `ts_ip "$0" "...message..." <ip args>`: wrapper around `ip` command with test context.
- `test_on '...'`: assertion helper checking expected output content.
- Test data:
  - Neighbor IP: `192.0.2.2` (documentation/test range).
  - MAC: `02:00:00:00:00:01`.
  - Device type: `dummy`.
- Uses `--json neigh get ...` and asserts JSON contains `"lladdr":"02:00:00:00:00:01"`.

### Dependencies
- Shell environment (`/bin/sh`).
- Test harness file `lib/generic.sh` and its helper functions.
- `ip` tooling from iproute2 with support for:
  - `link add ... type dummy`
  - `neigh add/list/get`
  - JSON output mode (`--json`)
- Kernel support for dummy interfaces and neighbor table manipulation.

### Integration role
- Lives in iproute2 testsuite under neighbor tests.
- Validates end-to-end CLI behavior and output formatting for core `ip neigh` operations.
- Acts as a baseline guard against regressions in command handling and JSON field emission.

### Risks / fragility
- Output-matching via substring (`test_on`) can be brittle if formatting/messages change.
- Assumes test harness handles cleanup of created dummy device; no explicit teardown shown here.
- Depends on environment permissions/capabilities (network namespace or CAP_NET_ADMIN-like privileges).
- JSON assertion checks one field only; may miss other semantic regressions.

### Study notes
- Good minimal example of testsuite style: setup via wrappers, perform action, assert by output probe.
- Demonstrates parallel validation of human-readable and JSON command paths.
- Useful entry point for understanding neighbor test coverage before extending edge cases (state transitions, replace/delete, error paths).

