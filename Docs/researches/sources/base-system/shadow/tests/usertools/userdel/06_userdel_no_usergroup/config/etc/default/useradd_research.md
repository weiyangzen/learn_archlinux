# Research: sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/default/useradd

Source group: `group-007999-48b06783e65b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` usertools tests: provides a custom `/etc/default/useradd` used in scenario `06_userdel_no_usergroup`. It defines deterministic `useradd(8)` defaults so account/group state during the test is predictable.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell value to verify config consumption instead of host defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home root for created users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so they should not affect behavior.

### Dependencies
- Parsed by `useradd(8)` from shadow utilities.
- Indirect dependency on test harness that mounts/copies this file into test `etc/default/useradd`.
- Depends on system/group DB semantics for `GROUP=10` and account aging fields.

### Integration role in this test area
Although the directory is for `userdel`, this file helps shape user creation preconditions before deletion is exercised (especially around default group behavior and account metadata). It supports reproducible setup for “no usergroup” behavior.

### Risks / gotchas
- `GROUP=10` is distro-specific; if group ID mappings differ in test environment, assumptions may break.
- `SHELL=/bin/foobar` may fail if tests accidentally require executable shell validity.
- Fixed historical `EXPIRE` date can trigger immediate-expired account states, which may affect unrelated assertions if not expected.
- Comment says `-n` behavior; semantics can differ across shadow versions, so version drift is a risk.

### Study notes
- For this case, verify exactly which setup command uses these defaults (`useradd` flags matter).
- Cross-check expected behavior when `-n` is or isn’t passed, since that controls whether `GROUP` is used versus per-user group creation.
- When analyzing failures, inspect effective `/etc/default/useradd` inside test sandbox first.

