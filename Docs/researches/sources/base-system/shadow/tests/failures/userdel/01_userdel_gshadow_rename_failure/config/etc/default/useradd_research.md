# Research: sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/default/useradd

Source group: `group-005525-6ff2d344bcbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` in a `shadow` failure test (`userdel` + `gshadow` rename failure scenario).
- Provides deterministic `useradd` defaults inside the test config root, so account-creation behavior in setup is controlled.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default shell value.
- `GROUP=10`: fixed default primary group when `-n` logic applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity grace period after password expiration.
- `EXPIRE=2007-12-02`: default account expiry date (hard-coded old date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior but inactive in this fixture.

**Dependencies**
- Consumed by `useradd(8)` behavior that reads `/etc/default/useradd`.
- Depends on `shadow` config parsing rules for `KEY=VALUE` lines and comment handling.

**Integration role**
- Lives under a failure-test case config tree, so it is likely injected into an isolated test environment/chroot.
- Supports reproducible preconditions for users/groups before `userdel` is exercised in the rename-failure path.

**Risks / edge concerns**
- Stale `EXPIRE` date can force immediate-expired accounts if used during setup, potentially affecting unrelated assertions.
- Nonexistent `/bin/foobar` shell may break login/shell-dependent test steps if any occur.
- Tight coupling to parser defaults: format changes in `shadow` could alter fixture effect.

**Study notes**
- Track where this fixture is mounted/copied during test execution to confirm scope.
- Verify whether the test actually invokes `useradd`; if not, this file may be passive context.
- Compare with sibling failure-case fixtures to see which keys are intentionally varied versus baseline.

