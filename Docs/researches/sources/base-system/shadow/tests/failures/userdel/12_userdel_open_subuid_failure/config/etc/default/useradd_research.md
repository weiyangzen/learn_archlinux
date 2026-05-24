# Research: sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/config/etc/default/useradd

Source group: `group-005570-39a06bca2651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/config/etc/default/useradd`

**Purpose**
- Test-fixture version of `/etc/default/useradd` used inside a Shadow test scenario (`failures/userdel/...`).
- Provides deterministic defaults for account creation during test setup, rather than relying on host/system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing behavior with unusual defaults.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/static, good for reproducibility).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate supported but disabled defaults in this fixture.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` logic (default-file parsing).
- Indirect dependency for tests that create users before exercising `userdel` failure paths.
- Depends on test environment file layout matching `/etc/default/useradd` inside fixture config.

**Integration role**
- Part of per-test config tree under `tests/failures/.../config/etc/default/`.
- Helps isolate test behavior from distro-specific `/etc/default/useradd` values.
- Supports reproducible setup inputs in a negative-path test focused on `userdel` and subuid handling.

**Risks**
- Nonexistent shell (`/bin/foobar`) can cause side effects if a test unexpectedly validates shell executability.
- Expire date in the past may force account-state edge behavior if tests assume active accounts.
- `HOME=/tmp` can create collisions or cleanup sensitivity in parallel/dirty test runs.

**Study notes**
- Verify where this fixture is mounted/copied in the test harness to confirm exact scope.
- Check whether the `12_userdel_open_subuid_failure` scenario creates users via `useradd`; if yes, these defaults materially influence preconditions.
- Compare with sibling failure tests’ `config/etc/default/useradd` to see which values are deliberately varied for fault isolation.

