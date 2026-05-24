# Research: sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/default/useradd

Source group: `group-007500-6494eebf74df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults used by the `shadow` usertools test `48_userdel_keep_group_if_primary_other_user`.
- Provides deterministic `/etc/default/useradd` values so test behavior does not depend on host/system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: forces a nonstandard shell value to verify config parsing/propagation.
- `GROUP=10`: default group ID when `useradd -n` is used (per inline comments).
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: grace period after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples (inactive).

**Dependencies**
- Consumed by `useradd(8)` behavior in test runtime.
- Semantics depend on `shadow` user management tools and test harness loading this file at `config/etc/default/useradd`.

**Integration role**
- Acts as environment/config input for a user deletion/group-retention scenario.
- In this test family, `GROUP` and default account properties can influence which primary groups are created/retained and how user records are shaped before `userdel` checks.

**Risks / edge cases**
- `EXPIRE` is a past date; if the test path touches login/expiry validation, account state may be immediately expired.
- `SHELL=/bin/foobar` may be invalid on real systems; safe for parsing tests but risky if execution/login is attempted.
- `GROUP=10` assumes stable meaning of GID 10 in test context; mapping can differ across distros unless isolated by fixture data.
- Comments describe behavior tied to `-n`; mismatches with current `useradd` implementation could cause brittle expectations.

**Study notes**
- Correlate with the test script to confirm which fields are asserted vs merely present.
- Check whether the harness chroots/mocks NSS/group files; this determines whether `GROUP=10` is symbolic or concrete.
- Verify if this fixture is reused across multiple tests; if so, changes can have cross-test impact.

