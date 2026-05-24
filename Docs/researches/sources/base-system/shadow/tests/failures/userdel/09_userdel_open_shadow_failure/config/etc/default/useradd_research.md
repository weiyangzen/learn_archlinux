# Research: sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/config/etc/default/useradd

Source group: `group-005558-733b6d7d6bcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/09_userdel_open_shadow_failure/config/etc/default/useradd`

### Purpose
Test-fixture version of `/etc/default/useradd` used in a Shadow test scenario (`userdel` failure case). It provides deterministic defaults for account creation behavior inside the test environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config parsing without relying on real shells.
- `GROUP=10`: fixed default group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: overrides default home base directory.
- `INACTIVE=12`: account disable interval after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional behavior but are inactive in this fixture.

### Dependencies
- Consumed by Shadow account-management tooling that reads `/etc/default/useradd` (primarily `useradd` behavior/config parsing).
- Depends on test harness mounting/copying this file into the expected path under a synthetic `etc` tree.

### Integration role
- Part of a failure-test configuration bundle under `tests/failures/.../config/etc/...`.
- Helps keep test conditions reproducible by pinning account defaults instead of inheriting host distro settings.

### Risks / edge cases
- Nonexistent shell (`/bin/foobar`) can break tests if they unexpectedly require a valid executable shell.
- Hardcoded `GROUP=10` and dated `EXPIRE` may encode distro/time-specific assumptions.
- If reused outside isolated test fixtures, these defaults could create invalid or surprising accounts.

### Study notes
- This file is configuration data, not logic; key review focus is how the test harness injects it and which binary/code path actually reads it.
- In this specific `userdel` failure test directory, verify whether `useradd` defaults are directly exercised or only present as shared fixture state.

