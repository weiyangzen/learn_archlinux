# Research: sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/default/useradd

Source group: `group-007024-a15dcc5d9202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` default settings (`/etc/default/useradd`) used in the Shadow test case `12_useradd_invalid_subuid_configuration1`.
- Provides deterministic defaults so test behavior is reproducible in an isolated config tree.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing acceptance/propagation of configured defaults.
- `GROUP=10`: default group id when `-n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace period after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/expired date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior not enabled here.

**Dependencies**
- Consumed by `useradd` logic in Shadow when reading `/etc/default/useradd`.
- Behavior may interact with account creation, shell validation policy, group handling, and account aging defaults.

**Integration Role**
- Part of a test-local pseudo-root config (`.../config/etc/default/useradd`) rather than host system config.
- Supports the subids test scenario by controlling unrelated defaults while subuid/subgid handling is exercised elsewhere in the test setup.

**Risks / Edge Cases**
- Nonexistent shell (`/bin/foobar`) can trigger validation or runtime differences across builds/options.
- Very old `EXPIRE` date can force immediate-expiry semantics if applied to created users.
- If test harness accidentally uses host config instead of this fixture, results become nondeterministic.

**Study Notes**
- This file itself does not define subuid/subgid ranges; for the core “invalid subuid configuration” behavior, correlate with subid-specific files and assertions in the same test directory.
- Useful as a reminder that Shadow tests often pin many defaults to isolate one failure mode.

