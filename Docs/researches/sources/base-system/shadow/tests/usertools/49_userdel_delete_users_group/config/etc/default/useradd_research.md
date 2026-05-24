# Research: sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/default/useradd

Source group: `group-007504-011cb0d724f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/49_userdel_delete_users_group/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` user tools: a custom `/etc/default/useradd` used to force deterministic defaults during the `49_userdel_delete_users_group` scenario. It defines nonstandard defaults so tests can verify behavior against explicit baseline values rather than host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users in this test context.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Optional but commented:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd(8)` behavior in shadow utilities.
- Implicitly tied to test harness setup that places this file under test root (`config/etc/default/useradd`) and runs user-management commands against it.
- Depends on parser support for classic `KEY=value` entries and comments.

### Integration role
Provides controlled defaults that influence account creation side effects before deletion logic is exercised. In a `userdel`-focused test, this helps ensure user/group lifecycle starts from known account metadata and directory/group defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may be intentionally invalid on real systems; safe for fixture use but would break real logins.
- `EXPIRE=2007-12-02` is in the past, so created accounts may be immediately expired depending on code path.
- `HOME=/tmp` can cause collisions or cleanup sensitivity in parallel tests.
- `GROUP=10` assumes a specific GID meaning; portability risk across distros/environments.

### Study notes
- Pay attention to whether the test asserts defaults directly or only relies on indirect effects.
- Check if `useradd -n` is actually used; `GROUP` only applies there per comments.
- Compare with other test fixtures in `shadow/tests/usertools/*/config/etc/default/useradd` to see which defaults are varied to target specific behaviors.

