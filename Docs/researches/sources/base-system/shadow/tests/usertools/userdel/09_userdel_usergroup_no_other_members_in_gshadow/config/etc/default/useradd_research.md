# Research: sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/default/useradd

Source group: `group-008011-bb5f3a232abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usertools/userdel` scenario `09_userdel_usergroup_no_other_members_in_gshadow`.
- Provides a controlled `/etc/default/useradd` so tests run with deterministic account-creation defaults rather than host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: forces a nonstandard default shell to verify config parsing/propagation.
- `GROUP=10`: default primary group when `useradd -n` is used (instead of creating per-user group).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate optional behavior not enabled in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Consumed by Shadow `useradd` logic that reads `/etc/default/useradd`.
- Indirectly affects `userdel` test behavior because created test users/groups inherit these defaults.
- Depends on test harness mounting/copying this file into the test environment path as `etc/default/useradd`.

**Integration role in this test**
- Sets up account/group state before deletion checks.
- In a `userdel` + `gshadow` membership scenario, `GROUP=10` and default user-group handling comments are especially relevant to whether a private user group exists and how cleanup is expected.

**Risks / edge cases**
- `EXPIRE` is in the past; if test logic evaluates account validity strictly, behavior may differ across implementations/time handling.
- `SHELL=/bin/foobar` may not exist; safe if only stored as metadata, risky if any login/shell execution path is invoked.
- Using `/tmp` as home base can interact with cleanup logic and shared temp-state if isolation is weak.
- Semantics of `GROUP` vs default “create user group” behavior can be subtle; misreading this can cause incorrect expectations in user/group deletion assertions.

**Study notes**
- Correlate with test scripts that call `useradd` (`-n`, `-g`, defaults) to see which fields are actually exercised.
- Check companion fixtures (`/etc/login.defs`, passwd/group/gshadow setup) to understand full identity lifecycle in this case.
- For debugging failures, verify final created entries in `passwd`, `group`, and `gshadow` to confirm defaults were applied as intended.

