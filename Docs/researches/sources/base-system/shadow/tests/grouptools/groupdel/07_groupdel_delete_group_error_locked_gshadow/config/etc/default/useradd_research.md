# Research: sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/default/useradd

Source group: `group-006143-f884e44d2746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside a `shadow` test scenario.
- Provides a controlled `/etc/default/useradd` so account/group setup in the test environment is deterministic.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify fixture-controlled behavior instead of host defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: grace period after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/static test value).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults for those are not enabled by this file.

**Dependencies**
- Consumed by `useradd` from the `shadow` suite.
- Semantics depend on `useradd` option handling (`-n`, `-g`) and account creation code paths in shadow tools.

**Integration role in this test**
- Located under a `groupdel` test case, so this config is likely part of broader fixture setup for creating prerequisite users/groups before `groupdel` is exercised.
- Helps keep setup reproducible across environments by pinning defaults.

**Risks / gotchas**
- Very non-production values (`/bin/foobar`, old `EXPIRE` date) can break setup if reused outside isolated tests.
- If test isolation leaks, these defaults could cause confusing failures in unrelated account-creation steps.
- Commented settings may cause behavior differences vs systems expecting explicit `SKEL`/mail spool policy.

**Study notes**
- Treat this as fixture data, not recommended defaults.
- When debugging this `groupdel` case, verify whether failing behavior is from `groupdel` logic or earlier `useradd`-driven fixture creation under these defaults.

