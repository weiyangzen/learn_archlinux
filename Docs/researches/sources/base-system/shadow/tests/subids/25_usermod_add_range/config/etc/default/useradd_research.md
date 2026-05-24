# Research: sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/default/useradd

Source group: `group-007076-71162fc13b35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults used in the Shadow test scenario `subids/25_usermod_add_range`.
- Overrides system defaults in an isolated test config tree so account-creation behavior is deterministic.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for newly created users.
- `GROUP=10`: default primary group only when `useradd -n` is used (per inline comments).
- `HOME=/tmp`: base/default home directory.
- `INACTIVE=12`: disable account 12 days after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options document optional behavior:
  - `SKEL` for skeleton files source.
  - `CREATE_MAIL_SPOOL` for mail spool creation.

**Dependencies**
- Consumed by Shadow’s `useradd` implementation and test harness that points to this config path.
- Behavior depends on `useradd` flag combinations (`-n`, `-g`) as noted in comments.
- Interacts with account/group state in test environment (UID/GID policy, filesystem layout like `/tmp`).

**Integration role**
- Provides controlled defaults for tests around user/group/subid workflows.
- Helps ensure tests validate tool logic rather than host distro defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` is likely non-existent on real systems; safe for tests but invalid for production-like expectations.
- `EXPIRE=2007-12-02` is in the past, which can force immediately expired accounts and may mask unrelated failures.
- `HOME=/tmp` can cause collisions or unexpected permissions behavior across tests if isolation is weak.
- `GROUP=10` is distro-specific assumption and may not map to “users” outside Debian-like layouts.

**Study notes**
- This file is intentionally “opinionated” to stress/default-path behavior in tests, not to mirror sane system defaults.
- When debugging failures, check whether test invocation actually points at this `config/etc/default/useradd` rather than host `/etc/default/useradd`.
- Pay attention to comment-documented semantics (`-n` interaction), since assertions may hinge on those branches.

