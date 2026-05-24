# Research: sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/default/useradd

Source group: `group-008194-088979143bdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/45_usermod-u_change_mailbox_owner/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside the `shadow` test case `45_usermod-u_change_mailbox_owner`.
- Provides a controlled `/etc/default/useradd` so account-creation behavior is deterministic during the test setup.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard default shell.
- `GROUP=10`: default primary group only when `useradd -n` is used (per comments).
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented examples, not active.

**Dependencies**
- Parsed by Shadow’s `useradd` implementation and test harness that stages this file as `/etc/default/useradd`.
- Behavior also depends on command-line flags used by test setup (`-n`, `-g`, etc.), since defaults are conditional.

**Integration role**
- Supports `usermod -u` mailbox-owner-change test indirectly by controlling how prerequisite users are created.
- Helps isolate test outcomes from host distro defaults and local `/etc/default/useradd`.

**Risks / fragility**
- Nonexistent shell (`/bin/foobar`) can fail in environments that validate shell existence more strictly.
- `GROUP=10` may map differently across systems if group database assumptions leak into test env.
- Old fixed `EXPIRE` date can cause account state side effects if expiry is evaluated during setup.
- Commented `CREATE_MAIL_SPOOL` means mail spool creation policy may come from other defaults, which can affect mailbox-related tests if not otherwise controlled.

**Study notes**
- For this test family, verify where user creation happens and which `useradd` flags are used; that determines whether these defaults actually apply.
- Cross-check related fixture files (`login.defs`, passwd/group seeds, mail spool setup) to understand mailbox ownership expectations end-to-end.

