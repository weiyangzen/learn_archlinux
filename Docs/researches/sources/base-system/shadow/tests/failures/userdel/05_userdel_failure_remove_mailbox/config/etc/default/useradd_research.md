# Research: sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/default/useradd

Source group: `group-005541-332225c8e7ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-case suite (`userdel` mailbox removal scenario).
- Provides a deterministic `/etc/default/useradd` so account creation/default handling in the test environment is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing that unrelated odd defaults don’t mask the target failure.
- `GROUP=10`: fixed default group ID for predictable user/group assignment behavior.
- `HOME=/tmp`: forces home under `/tmp`, likely simplifying sandboxed test setup/cleanup.
- `INACTIVE=12`: default inactive period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date (historical value, strong deterministic signal).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented documentation (not active settings).

**Dependencies**
- Consumed by Shadow account-management tools (`useradd` behavior), indirectly affecting preconditions for `userdel` tests.
- Relies on parser/semantics of `/etc/default/useradd` in the test runtime.

**Integration role**
- Lives under a failure test case config tree, so it is part of isolated test environment provisioning.
- Helps ensure the `userdel` failure being tested is due to mailbox-removal logic, not ambient host defaults.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) can break setup if test harness unexpectedly requires valid login shell execution.
- Hardcoded old `EXPIRE` may create time-sensitive behavior if test logic depends on account state.
- `HOME=/tmp` and fixed `GROUP=10` can collide with concurrent tests if isolation is weak.

**Study notes**
- For this test family, verify where this fixture is mounted/copied into runtime (`/etc/default/useradd`).
- Confirm whether mailbox creation is controlled elsewhere, since `CREATE_MAIL_SPOOL` is commented out here.
- Check companion files in the same case directory to identify the exact failure trigger path for `userdel`.

