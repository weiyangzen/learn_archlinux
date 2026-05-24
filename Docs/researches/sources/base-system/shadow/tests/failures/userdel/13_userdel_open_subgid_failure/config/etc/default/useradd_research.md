# Research: sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/default/useradd

Source group: `group-005574-ae4393ce3e8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/default/useradd`

- **Purpose**: Test fixture for Shadow’s failure-case suite. It provides a controlled `/etc/default/useradd` so test behavior is deterministic when exercising `userdel` failure paths (`open_subgid` scenario).
- **Important configuration keys**:
  - `SHELL=/bin/foobar` (intentionally unusual/nonstandard shell path)
  - `GROUP=10`
  - `HOME=/tmp`
  - `INACTIVE=12`
  - `EXPIRE=2007-12-02`
  - `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples
- **Dependencies**:
  - Consumed by Shadow account-management tooling that reads `useradd` defaults (notably `useradd(8)` behavior and any shared default-parsing paths used in tests).
  - Depends on test harness mounting/using this file as the active default config during the case.
- **Integration role**:
  - Acts as static input data under `tests/failures/.../config`, likely injected into an isolated test root/chroot.
  - Ensures account defaults are known and stable so the test isolates the targeted failure condition rather than host-specific defaults.
- **Risks / gotchas**:
  - If accidentally used outside test isolation, values are unsafe for real systems (`/bin/foobar`, expired date in 2007, `/tmp` home).
  - Some keys may be irrelevant to `userdel` directly; fixture drift can still affect setup/teardown user creation paths and cause misleading failures.
- **Study notes**:
  - This file is valuable mainly as **test determinism scaffolding**, not business logic.
  - When debugging this test family, verify which tools in setup phase read `useradd` defaults; fixture values may influence preconditions even if the asserted failure is in `userdel`/`subgid` handling.

