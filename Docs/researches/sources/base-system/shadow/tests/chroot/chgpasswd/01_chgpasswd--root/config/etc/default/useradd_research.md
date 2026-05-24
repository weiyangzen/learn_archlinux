# Research: sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/default/useradd

Source group: `group-004664-c0f5db0b3816`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` inside a chrooted test environment for `shadow`’s `chgpasswd --root` scenario.
- Provides deterministic `useradd` defaults so account-related behavior in tests is isolated from host system policy.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify defaults are read from chroot config rather than host defaults.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: account disable delay (days) after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so those defaults are not explicitly controlled here.

**Dependencies**
- Consumed by `useradd(8)` semantics in the shadow toolchain.
- Depends on chroot test harness mounting/using this file at `etc/default/useradd` relative to test root.

**Integration role**
- Acts as policy input in the `01_chgpasswd--root` test setup under `tests/chroot/chgpasswd/.../config`.
- Helps validate that operations under `--root` respect target-root config rather than global host config.

**Risks**
- Hardcoded `EXPIRE` date is in the past; can cause immediate-expiry behavior if user creation is part of the flow.
- Invalid shell path may break login-related assumptions if later steps require executable shell.
- If test logic unintentionally depends on host defaults, this fixture can expose brittle behavior.

**Study notes**
- Correlate with test scripts in the same case to see which fields are asserted vs incidental.
- Verify whether `chgpasswd` path here is indirect (through precreated users) or directly coupled to `useradd` execution.
- Check for sibling fixtures in nearby tests to identify which defaults are varied intentionally across cases.

