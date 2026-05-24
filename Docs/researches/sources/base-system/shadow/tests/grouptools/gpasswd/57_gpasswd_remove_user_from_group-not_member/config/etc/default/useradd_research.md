# Research: sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/config/etc/default/useradd

Source group: `group-005963-24c73cfe178d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in the `gpasswd` test scenario `57_gpasswd_remove_user_from_group-not_member`.
- Provides deterministic non-default account-creation settings so test behavior is isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options shown but inactive: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by `useradd(8)` logic in shadow tools during test execution.
- Interacts indirectly with group-management test flow (`gpasswd`) when users/groups are prepared in fixture setup.

**Integration role**
- Lives under test-local `config/etc/default/useradd`, indicating an injected config tree for this specific test case.
- Helps ensure reproducible preconditions when creating users that may later be added/removed from groups.

**Risks / edge considerations**
- Extreme/nonstandard values (`/bin/foobar`, old `EXPIRE` date) may intentionally force edge behavior; if reused unintentionally outside this test, account creation/login assumptions could break.
- `GROUP=10` can be environment-sensitive if test isolation fails and host GID semantics leak in.
- Date-based default (`EXPIRE`) can produce brittle outcomes if test assertions depend on account validity timing.

**Study notes**
- Confirm how the test harness mounts or points tools to this `config` path instead of system `/etc/default/useradd`.
- Check whether this fixture is only for setup or also part of assertion logic (e.g., expected warnings/errors from expired defaults).
- Compare with neighboring `gpasswd` test fixtures to identify which fields are varied per scenario.

