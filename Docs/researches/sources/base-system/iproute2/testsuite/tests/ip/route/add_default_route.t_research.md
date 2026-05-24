# Research: sources/base-system/iproute2/testsuite/tests/ip/route/add_default_route.t

Source group: `group-003367-5081bac5ae2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/testsuite/tests/ip/route/add_default_route.t`

**Purpose**
- Regression-style shell test for `iproute2` that verifies adding a default route works correctly for both IPv4 and IPv6, and remains singular/unchanged after adding additional non-default routes.

**Important symbols / configuration**
- `DEV=dummy0`: temporary dummy interface used as isolated test device.
- `. lib/generic.sh`: imports test harness helpers.
- `ts_log`: emits test phase heading.
- `ts_ip "$0" "...desc..." <ip args>`: wrapper around `ip` command execution + logging/assert behavior from harness.
- `test_on "<expected line>"`: asserts command output contains exact expected default route text.
- `test_lines_count 1`: asserts only one default route line is present.

**Dependencies**
- Runtime:
  - POSIX shell (`/bin/sh`)
  - `ip` tooling from iproute2
  - kernel support for dummy netdevice, IPv4/IPv6 routing
- Harness:
  - `lib/generic.sh` providing `ts_ip`, `ts_log`, `test_on`, `test_lines_count`

**Integration role in testsuite**
- Sits in `testsuite/tests/ip/route/` as a focused behavior check for default-route handling.
- Validates both families in one script:
  - IPv4 path: add addr, add default via `1.1.1.2`, verify uniqueness after adding `2.2.2.0/24`.
  - IPv6 path: add addr, add default via `dead:beef::2`, verify uniqueness after adding `cafe:babe::/64`.
- Cleans up by deleting `dummy0`, helping keep test isolation across suite runs.

**Risks / edge cases**
- Assumes no conflicting pre-existing state around `dummy0`; parallel tests reusing same name could collide.
- Uses fixed gateways (`1.1.1.2`, `dead:beef::2`) without explicit neighbor setup; behavior depends on route add semantics not requiring reachability at add-time.
- String matching is strict; output formatting changes in `ip route show` could break test despite functional correctness.
- Cleanup only at end; early failure could leave interface behind unless harness traps/teardown globally.

**Study notes**
- Good reference for minimal default-route test pattern in iproute2 harness.
- Demonstrates a common assertion strategy: validate expected route text plus enforce single-line count to catch duplicate defaults.
- Useful starting point if extending coverage to metric/table/proto variants of default routes.

