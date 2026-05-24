# Research: sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd

Source group: `group-005772-d6a0b90e01ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/07_gpasswd_change_member_list-no_shadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults used in the `gpasswd` test scenario `07_gpasswd_change_member_list-no_shadow_group`.
- Provides deterministic account-creation defaults so test behavior is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: forces a nonstandard default shell.
- `GROUP=10`: sets default primary group when relevant (`-n` behavior notes are included in comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: inactivity period after password expiration.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but intentionally not set.

**Dependencies**
- Consumed by `useradd(8)` logic (Shadow tools parsing `/etc/default/useradd`).
- Indirect dependency on test harness that stages this file under a test root.
- Behavior also depends on group/account files present in the same fixture set.

**Integration role**
- Supports a `gpasswd`-focused test by shaping how any test-created users are initialized.
- Ensures user metadata (shell, home, expiry/inactive defaults) is predictable while validating group member list changes in a “no shadow group” setup.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is intentionally in the past; if a test unexpectedly authenticates/logs in such users, it may fail for reasons unrelated to group editing.
- `SHELL=/bin/foobar` may not exist; safe for metadata checks, risky if shell execution is assumed.
- `GROUP=10` assumes fixture/group DB consistency; mismatch can create brittle failures.
- `HOME=/tmp` can mask home-directory-related issues by using a globally writable path.

**Study notes**
- This file is mostly about *controlling side effects* from `useradd`, not testing `useradd` itself.
- When debugging this test, verify whether failures stem from `gpasswd` member logic or from account defaults (expired account, invalid shell, missing GID).

