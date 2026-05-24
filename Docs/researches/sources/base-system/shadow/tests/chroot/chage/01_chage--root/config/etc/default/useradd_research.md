# Research: sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/default/useradd

Source group: `group-004659-4aedf96633df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/default/useradd`

### Purpose
This is a test fixture for Shadow’s chroot-based `chage --root` test case. It defines `/etc/default/useradd` values inside a synthetic root so account-aging/user-creation behavior can be exercised with known defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; helps verify config parsing/propagation rather than real login usability.
- `GROUP=10`: sets fallback primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: account disable delay (days) after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date; fixed historical value for deterministic test behavior.
- Commented optional knobs:
- `SKEL` (skeleton directory copy source).
- `CREATE_MAIL_SPOOL` (mail spool creation toggle).

### Dependencies
- Consumed by `useradd(8)` logic in Shadow.
- Relevant to tests invoking account creation/aging behavior under `--root` chroot context.
- Semantics depend on Shadow’s parser for `/etc/default/useradd` and `useradd` option interactions (`-n`, `-g`, etc.).

### Integration role
This file seeds baseline account defaults in the chroot test environment so adjacent test scripts can assert that root-relative config is honored and that aging metadata defaults are applied predictably.

### Risks / edge cases
- `SHELL=/bin/foobar` and `EXPIRE` in the past can cause failures outside controlled test scope; this should remain isolated to test fixtures.
- Date parsing can be locale/format sensitive if parser behavior changes.
- `GROUP=10` assumes test environment/group mapping expectations; brittle if tests implicitly depend on host-like group semantics.

### Study notes
- Distinguish default-file effects from CLI overrides in `useradd`.
- Track how `chage --root` tests validate aging fields when defaults include `INACTIVE`/`EXPIRE`.
- Useful fixture for understanding Shadow’s “configuration in alternate root” behavior rather than real system provisioning defaults.

