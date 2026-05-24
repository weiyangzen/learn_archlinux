# Research: sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/default/useradd

Source group: `group-007344-1ebe250892fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools test `09_userdel_del_homedir`.
- Provides a non-default `useradd` configuration to control account creation behavior in the test environment (especially home directory location and account metadata), so later `userdel` behavior can be validated predictably.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default login shell; helps confirm test-created users inherit config values from this file.
- `GROUP=10`: default primary group only when `useradd -n` is used (as comment states); otherwise normal behavior is per-user group creation unless overridden.
- `HOME=/tmp`: default base home directory path for newly created users.
- `INACTIVE=12`: account disable period after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented options indicate supported knobs but not active in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Consumed by `useradd(8)` logic in the Shadow suite.
- Indirectly affects `userdel` test outcomes because created-user attributes (home path, account state) come from this config.
- Depends on presence/interpretation of `/etc/default/useradd` semantics in the tested build/runtime.

**Integration role in test flow**
- Acts as injected config under test-local `config/etc/default/useradd`.
- Likely loaded before account creation steps in this test case; resulting user records/home paths become inputs to `userdel --remove` (`-r`) behavior checks.

**Risks / edge cases**
- `EXPIRE=2007-12-02` may produce immediately expired accounts depending on test date; safe only if tests don’t require successful interactive login or non-expired state.
- `SHELL=/bin/foobar` may be nonexistent; can fail in contexts validating shell existence.
- `HOME=/tmp` can increase collision risk or cleanup sensitivity if multiple tests share namespace/users.
- `GROUP=10` assumes stable group mapping in fixture environment when `-n` path is exercised.

**Study notes**
- Key for understanding this test is separating:
  1. `useradd` defaults used at creation time, vs.
  2. `userdel` deletion/removal semantics being asserted.
- The comments in-file are part of intent documentation; they explain when each variable is actually applied (notably `GROUP` behavior with `-n`).

