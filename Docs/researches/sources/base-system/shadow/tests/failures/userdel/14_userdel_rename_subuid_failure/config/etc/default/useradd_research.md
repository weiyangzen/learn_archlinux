# Research: sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/default/useradd

Source group: `group-005578-afc50cb564a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s failure test case `userdel_rename_subuid_failure`.  
It provides a controlled `/etc/default/useradd` so account-management behavior is deterministic during the scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard default shell value.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: days after password expiry before disablement.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical, fixed).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so not active.

### Dependencies
- Consumed by Shadow tools that read `/etc/default/useradd` (primarily `useradd`, potentially test setup helpers invoking account creation).
- Depends on test harness mounting/copying this file into the test environment path `config/etc/default/useradd`.

### Integration role
- Part of a failure-focused test input set under `tests/failures/userdel/...`.
- Helps ensure the `userdel`/subuid rename failure path is tested with known account defaults, reducing host-environment variance.

### Risks / gotchas
- `SHELL=/bin/foobar` may fail if any test step assumes shell exists/executable.
- `EXPIRE=2007-12-02` can trigger immediate expiration semantics; tests must expect this.
- `HOME=/tmp` can cause collisions or cleanup sensitivity in parallel test runs.
- `GROUP=10` may be invalid or mapped differently unless the test environment defines it consistently.

### Study notes
- This file is configuration data, not logic; behavior is in binaries/scripts that parse it.
- For debugging test failures, verify which keys are actually read in this specific scenario (`userdel` vs setup `useradd` steps).
- Compare with neighboring failure-case fixtures to identify which defaults are intentionally varied for this test.

