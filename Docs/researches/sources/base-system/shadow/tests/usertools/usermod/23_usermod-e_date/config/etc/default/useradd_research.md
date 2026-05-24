# Research: sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/default/useradd

Source group: `group-008104-2e971a8c65b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in the `usermod` test case `23_usermod-e_date`.
- Provides deterministic default account-creation values, especially date-related defaults (`EXPIRE`, `INACTIVE`) relevant to expiry behavior testing.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: Nonstandard shell value to make default-shell usage explicit in tests.
- `GROUP=10`: Default primary group when `useradd -n` is used.
- `HOME=/tmp`: Default base home directory.
- `INACTIVE=12`: Days after password expiry before account disable.
- `EXPIRE=2007-12-02`: Default account expiration date (core for date-handling scenarios).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Consumed by Shadow tools that read `/etc/default/useradd` (primarily `useradd`; possibly indirectly relevant to `usermod` test setup).
- Depends on parser support for `YYYY-MM-DD` date format and key-value parsing with comments.

**Integration role in test suite**
- Acts as controlled config input under test-local `config/etc/default/useradd`.
- Enables reproducible expectations independent of host `/etc/default/useradd`.

**Risks / edge cases**
- Hardcoded historical `EXPIRE` date can create brittle expectations if tests assume current/future semantics.
- `SHELL=/bin/foobar` may fail in environments validating shell existence.
- `GROUP=10` may map differently across distros if real system groups leak into test environment.
- Comments mention behavior tied to flags (`-n`, `-g`); mismatches with actual tool version semantics can cause false positives/negatives.

**Study notes**
- Verify how this fixture is injected (chroot, env override, or copied into test rootfs).
- Check whether `23_usermod-e_date` asserts parsing, normalization, or precedence between CLI `-e` and default `EXPIRE`.
- Confirm whether tests isolate NSS/group databases; `GROUP=10` is only stable with full fixture isolation.

