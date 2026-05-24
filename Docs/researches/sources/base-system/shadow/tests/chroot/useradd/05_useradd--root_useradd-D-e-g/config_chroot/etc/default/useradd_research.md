# Research: sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config_chroot/etc/default/useradd

Source group: `group-004770-fc40d3bf1ebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config_chroot/etc/default/useradd`

### Purpose
Test fixture for Shadow `useradd` behavior inside a chrooted test environment, specifically around `useradd -D` defaults and likely `-e`/`-g` interactions (based on directory name).  
It defines deterministic nonstandard defaults so tests can verify that `useradd` reads and applies `/etc/default/useradd` correctly.

### Important symbols / configuration
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: fallback primary group when `-n` is used; comments note Debian-style `users` GID.
- `HOME=/tmp`: default base home directory path.
- `INACTIVE=12`: account disable delay (days) after password expiration.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options (inactive in this fixture).

### Dependencies
- Consumed by Shadow `useradd(8)` implementation when operating in this test chroot.
- Depends on test harness invoking `useradd` with `--root` (or equivalent chroot context) so this file is read instead of host defaults.
- Interacts with system account/group DB state inside chroot (`/etc/passwd`, `/etc/group`) for group/home/expiry effects.

### Integration role
- Provides controlled defaults for regression testing.
- Supports assertions that `useradd -D` reports these values and that user creation inherits them unless overridden by CLI flags.
- Ensures test coverage of config-file-driven behavior, not just command-line defaults.

### Risks / edge cases
- `EXPIRE=2007-12-02` is intentionally old; if reused outside tests it would create immediately expired accounts.
- `GROUP=100` assumes GID existence/meaning in test chroot; missing or remapped group could change expected outcomes.
- `HOME=/tmp` is atypical and may create surprising home placement if test isolation is weak.
- Date parsing can be locale/format sensitive if implementation changes.

### Study notes
- For adjacent tests, compare expected output of `useradd -D` against these exact keys.
- Check whether `-e` and `-g` CLI args override `EXPIRE`/`GROUP` as intended.
- Validate that commented keys (`SKEL`, `CREATE_MAIL_SPOOL`) remain inactive unless explicitly enabled in a test variant.

