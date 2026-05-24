# Research: sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/default/useradd

Source group: `group-005345-c303a610505f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/06_grpck_sort_gshadow_rename_failure/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` failure-path testing. This file provides a synthetic `/etc/default/useradd` used in the `grpck` failure scenario (`06_grpck_sort_gshadow_rename_failure`), so account/group tooling runs with controlled defaults during the test.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to avoid relying on host defaults.
- `GROUP=10`: fixed default group ID for user creation when applicable.
- `HOME=/tmp`: forces created home paths under `/tmp`.
- `INACTIVE=12`: password-expiry inactivity window.
- `EXPIRE=2007-12-02`: explicit default account expiry date (historical/stale by real-world time, but deterministic for tests).
- Optional knobs are documented but disabled:
  - `SKEL` (commented)
  - `CREATE_MAIL_SPOOL` (commented)

### Dependencies
- Consumed by `useradd(8)` behavior in shadow utilities.
- Indirectly affects test setup/state when scripts/tools in this test create or inspect users/groups.
- Semantics depend on shadow’s parser for `/etc/default/useradd`.

### Integration Role
- Lives under a failure test case config tree, so it is likely copied/mounted as test-local `/etc/default/useradd`.
- Supports reproducibility: test behavior does not depend on the runner machine’s real `/etc/default/useradd`.

### Risks
- If accidentally used outside isolated test context, it could create users with invalid shell (`/bin/foobar`) and unexpected defaults (`HOME=/tmp`, `GROUP=10`, expired defaults).
- Historical `EXPIRE` value may trigger immediate-expiry logic; good for deterministic behavior but can confuse debugging if fixture intent is not known.

### Study Notes
- Treat as **test data**, not production guidance.
- When analyzing failures in this test, check whether user/group creation paths read this file and whether stale `EXPIRE` or invalid `SHELL` contributes to side effects.
- Compare with other `tests/failures/*/config/etc/default/useradd` fixtures to identify which parameters are varied per scenario.

