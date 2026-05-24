# Research: sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/default/useradd

Source group: `group-007528-555d4e090c9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` default configuration in the `55_userdel_busy_user` usertools test scenario.
- Provides deterministic non-standard defaults so test behavior is controlled and detectable.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell to verify config consumption.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate supported knobs but disabled in this fixture:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

**Dependencies**
- Parsed by Shadow `useradd(8)` logic (likely via `/etc/default/useradd` handling in test environment).
- Semantics depend on CLI options (`-n`, `-g`) and Shadow defaults behavior.
- Depends on test harness mounting/using this file as the effective config, not host system config.

**Integration role**
- Acts as an input config under `tests/usertools/.../config/etc/default/useradd`, implying it is injected into a sandbox/chroot-like test root.
- Supports validating user/account lifecycle behavior (`userdel_busy_user`) under explicit default-account policies.

**Risks / gotchas**
- `EXPIRE=2007-12-02` is in the past; if interpreted literally, created accounts may be immediately expired, which can alter test flow.
- `SHELL=/bin/foobar` may be nonexistent; tests must avoid requiring successful interactive shell execution.
- `HOME=/tmp` can cause collisions or cleanup sensitivity if multiple tests/users run concurrently.
- `GROUP=10` assumes that GID 10 exists and maps as expected inside test config.

**Study notes**
- Check corresponding test script assertions for which fields are expected to be honored vs ignored.
- Verify whether this fixture is copied verbatim into a temporary root and whether date handling is locale/timezone-sensitive.
- Cross-read with Shadow parser behavior for commented/absent keys and precedence against command-line overrides.

