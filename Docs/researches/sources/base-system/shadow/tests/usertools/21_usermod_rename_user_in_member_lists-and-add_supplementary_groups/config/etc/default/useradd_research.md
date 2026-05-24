# Research: sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/config/etc/default/useradd

Source group: `group-007392-583974c691c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/21_usermod_rename_user_in_member_lists-and-add_supplementary_groups/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` defaults, used in a `usermod` scenario (rename user in member lists + add supplementary groups).
- Provides deterministic `/etc/default/useradd` values so user/account behavior in tests is stable and non-host-dependent.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path, likely to verify config parsing/propagation rather than real login usability.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home path in this fixture.
- `INACTIVE=12`: lockout delay after password expiration.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical, deterministic test input).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Consumed by Shadow utilities/tests that read `/etc/default/useradd` (`useradd`, and indirectly scenarios involving `usermod` + group membership updates).
- Depends on test harness mounting or copying this file into an isolated test root so host `/etc/default/useradd` is not used.

**Integration role**
- Acts as configuration input for this specific regression/behavior test suite.
- Helps validate that user/group operations remain correct even with unusual defaults (nonstandard shell/home/expiry), reducing hidden assumptions in account-management code paths.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail if any test path unexpectedly validates executable existence instead of only reading config.
- Expired date (`2007-12-02`) can force immediate “expired account” semantics; useful for determinism but can confound unrelated assertions.
- `HOME=/tmp` can introduce collisions/cleanup issues if tests are not isolated.
- `GROUP=10` assumes a known group mapping in fixture passwd/group data; mismatch can cause nondeterministic failures.

**Study notes**
- For this work item, key check is whether rename/group-membership logic is independent from default-account fields.
- Verify test harness injects this file into chroot/test root and does not leak host defaults.
- When debugging failures, inspect whether failures come from account-expiry/shell-path side effects rather than member-list rename logic.

