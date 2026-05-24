# Research: sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/default/useradd

Source group: `group-007140-571931f07ea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` tooling: provides a controlled `/etc/default/useradd` used during `subids/41_usermod_locked_subuid` test execution.
- Encodes non-default values so tests can verify whether account-management commands honor or ignore defaults under locked/subuid scenarios.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path, useful for detecting default-shell propagation.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: inactivity grace period after password expiration.
- `EXPIRE=2007-12-02`: default account expiry date (historical/past date; good for edge behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, signaling “not set” behavior is also relevant.

**Dependencies**
- Parsed by `useradd(8)` default-config logic (shadow suite).
- Indirectly affects tests invoking user-management commands in this fixture-backed environment.
- Assumes test harness mounts/overlays this file at `/etc/default/useradd` inside the test sandbox.

**Integration role**
- Acts as environment input, not executable logic.
- Couples with the specific test case directory (`41_usermod_locked_subuid`) to make user defaults deterministic while validating subid/lock-related behavior elsewhere.

**Risks / caveats**
- `SHELL=/bin/foobar` may fail on real systems if executed outside isolated tests.
- `EXPIRE=2007-12-02` can force immediate expiry semantics; fragile if test expectations are date-sensitive.
- `HOME=/tmp` could create side effects if filesystem isolation is weak.
- Numeric `GROUP=10` is distro-dependent in meaning, so portability depends on test container image.

**Study notes**
- Compare this fixture with neighboring test configs to identify which fields are intentionally varied per case.
- Trace which command in this test actually consumes `useradd` defaults (direct `useradd` call vs helper).
- Verify whether locked-account/subuid logic should be independent of these defaults; if so, this file is mainly a regression guard against unintended coupling.

