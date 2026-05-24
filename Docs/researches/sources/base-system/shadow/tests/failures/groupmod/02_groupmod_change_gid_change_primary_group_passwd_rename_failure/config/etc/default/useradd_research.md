# Research: sources/base-system/shadow/tests/failures/groupmod/02_groupmod_change_gid_change_primary_group_passwd_rename_failure/config/etc/default/useradd

Source group: `group-005294-6dd6548cf4eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/groupmod/02_groupmod_change_gid_change_primary_group_passwd_rename_failure/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s failure-case scenario around `groupmod` changing a GID and renaming a primary group.  
This file provides deterministic `useradd` defaults so the test environment has controlled account/group behavior.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path, likely used to verify tools do not depend on a valid interactive shell.
- `GROUP=10`: default primary group when `useradd -n` is used; stabilizes group assignment in tests.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional behavior but are disabled in this fixture.

### Dependencies
- Consumed by Shadow account-management tooling (`useradd` behavior via `/etc/default/useradd` semantics).
- Indirectly affects `groupmod` failure-path tests because account/group metadata created earlier must be predictable.

### Integration role
Placed under a specific `tests/failures/groupmod/.../config/etc/default/` path, so it acts as test-local config injected into that scenario, not as production system policy.

### Risks
- Hard-coded historic `EXPIRE` date can force accounts into expired state, which may influence unrelated checks if test assumptions drift.
- Fake shell (`/bin/foobar`) could break test steps that attempt login/shell execution rather than pure metadata operations.
- `GROUP=10` assumes expected group ID mapping in fixture environment; mismatch can cause brittle failures.

### Study notes
- In this failure suite, account defaults are part of the test vector, not incidental config.
- When debugging this case, verify whether failures come from `groupmod` logic vs. side effects from account expiry/shell/home defaults set here.

