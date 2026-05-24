# Research: sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/config/etc/default/useradd

Source group: `group-005920-c3f1a404e5ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults under the `gpasswd` test case `46_gpasswd_-a_unknown_user`.
- Provides deterministic account-creation defaults so the test environment is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure tests do not rely on real interactive shells.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: forces test-created home directories under a temporary location.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options (not active).

**Dependencies**
- Parsed by `useradd` from `/etc/default/useradd` format (`KEY=VALUE`, comments with `#`).
- Behavior depends on how the test harness wires this file into the test root/config tree.

**Integration role**
- Supports a `gpasswd` scenario by shaping how any prerequisite users may be created during setup.
- Keeps test behavior stable across hosts by overriding system-specific defaults.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, so accounts created with this default may be immediately expired; tests must account for that.
- `SHELL=/bin/foobar` may fail if code paths validate shell existence.
- `HOME=/tmp` can cause collisions or cleanup issues if multiple tests share state.

**Study notes**
- This file appears intentionally “hostile”/non-default to expose hidden assumptions.
- For this test, focus on whether `gpasswd -a <unknown_user> ...` correctly fails independently of account-default side effects.

