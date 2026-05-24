# Research: sources/base-system/iproute2/testsuite/tests/ip/rule/dsfield.t

Source group: `group-003368-37700617c347`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/testsuite/tests/ip/rule/dsfield.t`

### Purpose
Validates `ip rule` handling of `dsfield` and `tos` selectors, ensuring both aliases behave consistently for IPv4 and IPv6 add/show/delete flows.

### Important symbols / configuration
- `#!/bin/sh`: POSIX shell test script.
- `. lib/generic.sh`: imports shared testsuite helpers.
- `ts_log`: emits test section header.
- `ts_ip "$0" "...desc..." ...`: wrapper executing `ip` command with logging/error handling.
- `test_on "tos 0x10"`: asserts command output contains normalized selector text.
- `test_lines_count 1`: asserts exactly one matching rule is shown.
- Address-family flags:
  - `-4` for IPv4 rules
  - `-6` for IPv6 rules
- Selector value under test: `0x10`.

### Dependencies
- Local testsuite helper library: `lib/generic.sh`.
- `ip` userspace tooling from iproute2 with support for `rule add/show/del`.
- Kernel routing policy database support for rule selectors (`tos`/`dsfield`) for both AF_INET and AF_INET6.

### Integration role
Part of iproute2 regression/behavior tests for policy routing CLI parsing and output normalization:
- Confirms `dsfield` input is accepted.
- Confirms `tos` input is accepted.
- Confirms displayed key is `tos 0x10` in both cases.
- Confirms no duplicate/multiple entries for each show filter.

### Risks / edge considerations
- Tests only one DS field value (`0x10`); no boundary/invalid-value coverage.
- Assumes output normalization string is exactly `tos 0x10`; formatting changes could break test without semantic regression.
- No explicit cleanup-on-failure guard beyond sequential deletes; early failure may leave residual rules.
- Relies on environment with sufficient privileges/network namespace setup.

### Study notes
- `dsfield` appears treated as a user-facing synonym of `tos` in `ip rule`.
- The script’s repeated 3-step pattern (add → show/assert → delete) is a reusable template for extending coverage (e.g., other selector values or masks).

