# Research: sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/default/useradd

Source group: `group-004764-f8db5580a8a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config_chroot/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults inside a chroot-style test setup.  
It defines deterministic `/etc/default/useradd` values so `useradd --root ... -D` behavior can be validated against known defaults.

### Important Symbols / Configuration
- `SHELL=/bin/sh`: default login shell.
- `GROUP=10`: default group used with `-n` behavior (per comments); otherwise user-private group creation remains default when `-n`/`-g` not set.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional defaults not active in this fixture.

### Dependencies
- Consumed by `useradd(8)` (shadow suite) when reading `/etc/default/useradd`.
- Depends on chroot-rooted file lookup (`--root`) so this file overrides host defaults.
- Indirectly tied to test expectations for default output/state from `useradd -D`.

### Integration Role
Placed under `tests/chroot/.../config_chroot/etc/default/useradd`, so it is part of test environment assembly rather than production system config.  
It provides controlled input to verify parsing and propagation of default account settings in chroot mode.

### Risks / Caveats
- `EXPIRE=2007-12-02` is intentionally old; if test logic assumes “future” dates, this could cause surprising outcomes.
- `GROUP=10` is distro/convention-sensitive (comment references Debian `100=users`), so portability assumptions must stay test-scoped.
- `HOME=/tmp` is nonstandard for real systems; safe in tests but risky if reused outside fixture context.

### Study Notes
- Verify which `useradd -D` fields are expected to echo these values verbatim versus normalized output.
- Check whether comments about `-n` semantics match current shadow implementation (possible drift over versions).
- Confirm chroot resolution precedence: this file should fully shadow host `/etc/default/useradd` during the test.

