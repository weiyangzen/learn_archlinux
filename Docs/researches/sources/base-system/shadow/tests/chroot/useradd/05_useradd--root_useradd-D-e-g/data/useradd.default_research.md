# Research: sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/data/useradd.default

Source group: `group-004771-ad738106ec5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/data/useradd.default`

**Purpose**
- Test fixture for `useradd` default configuration parsing in a chroot test scenario (inferred from path and filename).
- Encodes nonstandard defaults to verify `useradd` behavior around `-D` defaults plus `-e` (expire date) and `-g` (group) handling.

**Important symbols / configuration**
- `SHELL=/bin/sh`: default login shell.
- `GROUP=424242`: default primary group **when `-n` is used** (per comments); unusual value likely chosen to make test assertions obvious.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2012-12-12`: default account expiration date.
- `SKEL=/etc/skel`: skeleton files source directory.
- `CREATE_MAIL_SPOOL=no`: disables default mail spool creation.

**Dependencies**
- Consumed by `useradd(8)` configuration reader in the Shadow suite.
- Semantics depend on `useradd` option interactions (`-D`, `-n`, `-g`, `-e`) and test harness chroot environment.

**Integration role**
- Provides deterministic defaults for this test case so command behavior can be validated against known baseline values.
- Comments document expected interpretation, helping ensure fixture intent matches assertions.

**Risks / edge cases**
- Date is hardcoded and historically old (`2012-12-12`); tests must assert exact parsing/storage behavior, not “future validity.”
- `GROUP=424242` may be nonexistent in some environments; test likely expects lookup/validation behavior accordingly.
- `HOME=/tmp` and `CREATE_MAIL_SPOOL=no` can mask assumptions in other tests if fixtures are reused unintentionally.

**Study notes**
- Verify in surrounding test scripts whether assertions target:
  1. Output of `useradd -D`
  2. Effective defaults when creating a user
  3. Behavior differences with/without `-n` and explicit `-g`
- Confirm whether group existence is pre-created in fixture setup or intentionally missing to test failure paths.

