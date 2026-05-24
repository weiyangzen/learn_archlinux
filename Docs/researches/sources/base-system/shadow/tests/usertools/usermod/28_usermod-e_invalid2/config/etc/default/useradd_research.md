# Research: sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/default/useradd

Source group: `group-008124-9fad6890ef3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usermod` test case `28_usermod-e_invalid2`.
- Provides a custom `/etc/default/useradd` baseline so test behavior is deterministic, especially around account defaults and expiry handling.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure test logic is not relying on valid interactive shell defaults.
- `GROUP=10`: fixed default primary group ID behavior when `-n` is used.
- `HOME=/tmp`: overrides default home base directory.
- `INACTIVE=12`: default days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date (notably old/static, likely intentional for expiry-related scenarios).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by Shadow user-management tooling (`useradd` defaults; indirectly relevant to `usermod` tests that depend on account metadata state).
- Depends on parser behavior for `/etc/default/useradd` key-value format.

**Integration role in test suite**
- Acts as injected config under test sandbox path `config/etc/default/useradd`.
- Supports negative/edge-case validation in `usermod -e` invalid-date/expiry semantics by fixing surrounding defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail in environments that unexpectedly validate shell existence during setup.
- Static expired-looking date (`2007-12-02`) can create time-dependent assumptions if test harness does not isolate expected behavior.
- If test tooling accidentally uses host `/etc/default/useradd` instead of this fixture, results become nondeterministic.

**Study notes**
- For this test family, verify exactly when `usermod` reads/writes expiry fields versus when defaults from `useradd` matter.
- Trace fixture mounting/copying in test harness to confirm this file is the active config at runtime.
- Check whether failure expectation is tied to `-e` input parsing only, or combined with preexisting `EXPIRE`/`INACTIVE` state.

