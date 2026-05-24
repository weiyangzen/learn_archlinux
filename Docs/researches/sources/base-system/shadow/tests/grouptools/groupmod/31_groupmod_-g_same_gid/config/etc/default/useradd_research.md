# Research: sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/default/useradd

Source group: `group-006276-e5ee8a43beb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/31_groupmod_-g_same_gid/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `grouptools/groupmod` case `31_groupmod_-g_same_gid`.
- Provides a controlled `/etc/default/useradd` baseline so test behavior is deterministic and not affected by host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; helps verify code paths read config literally.
- `GROUP=10`: default primary group id used by `useradd` when relevant flags (`-n`) are involved.
- `HOME=/tmp`: default home base for created users in test context.
- `INACTIVE=12`: password-expiry inactivity grace period.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/expired, useful as a sentinel).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented reference options.

**Dependencies**
- Consumed by Shadow account-management tooling/tests that parse `/etc/default/useradd` (primarily `useradd`, potentially setup steps surrounding `groupmod` tests).
- Depends on parser support for key-value lines and comments in legacy/default-file format.

**Integration role**
- Lives under per-test `config/` path, implying test sandbox overlay or chroot-style config injection.
- Supports reproducible preconditions for a `groupmod -g` same-GID scenario by standardizing account defaults that might otherwise vary per environment.

**Risks / edge cases**
- Hard-coded odd values (`/bin/foobar`, old `EXPIRE`) can cause unrelated failures if test unexpectedly executes full account lifecycle checks instead of only parsing/isolated logic.
- `GROUP=10` may collide with environment assumptions if config isolation is broken.
- Behavior may differ across Shadow versions if default-file semantics changed.

**Study notes**
- Verify in the matching test script whether this file is read directly by `groupmod` or only during fixture user creation.
- Cross-check nearby `31_groupmod_-g_same_gid` assets for setup order and whether `useradd` invocation uses `-D`/defaults-sensitive paths.
- Treat this file as test data, not recommended production defaults.

