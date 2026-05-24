# Research: sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/default/useradd

Source group: `group-005546-f665b97a0a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s failure-path test (`userdel/.../06_userdel_failure_remove_file_homedir`).  
It provides a controlled `/etc/default/useradd` so account defaults are deterministic during setup/teardown of the test scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to avoid host-default leakage.
- `GROUP=10`: fixed default group when `useradd -n` behavior is exercised.
- `HOME=/tmp`: forces home defaults into a writable, disposable location.
- `INACTIVE=12`: sets account disable delay after password expiry.
- `EXPIRE=2007-12-02`: hard-coded default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` behavior in test execution.
- Indirectly impacts `userdel` test setup, since created users/home layout depend on these defaults.
- Assumes Shadow tools read this fixture instead of system-global `/etc/default/useradd`.

### Integration role
This file is part of a test-local config tree (`config/etc/default/...`) used to isolate the failure test from host configuration.  
It helps reproduce specific preconditions before exercising `userdel` home-removal failure logic.

### Risks
- `EXPIRE=2007-12-02` may force immediate-expired accounts depending on test clock assumptions.
- `SHELL=/bin/foobar` may break flows if any test step requires a valid login shell.
- `HOME=/tmp` can increase collision risk across parallel tests if usernames/paths are not isolated.

### Study notes
- Verify how the harness injects this file (chroot, env override, or copied rootfs).
- Check whether this case depends on expired-account semantics or if `EXPIRE` is incidental.
- Trace where home path is created and made non-removable to trigger the expected `userdel` failure.

