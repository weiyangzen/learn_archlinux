# Research: sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/default/useradd

Source group: `group-007552-009b9daa2c36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `useradd` defaults file (`/etc/default/useradd`) used in a `userdel` symlink/home-directory behavior test scenario. It provides deterministic account-creation defaults so test setup can control user metadata and home placement before deletion logic is exercised.

### Important symbols / configuration
- `SHELL=/bin/foobar`: forces a nonstandard default shell to verify config parsing/propagation rather than relying on host defaults.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory, relevant for deletion tests involving home paths/symlink handling.
- `INACTIVE=12`: default inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiration date (intentionally static for reproducibility).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

### Dependencies
- Consumed by Shadow utilities (`useradd`, indirectly affecting `userdel` test preconditions).
- Depends on parser behavior for `/etc/default/useradd` key-value format.
- Test harness likely overlays this file into an isolated test rootfs/chroot-like config tree.

### Integration role
This file is not production policy; it is controlled test input. It shapes how test users are created so the subsequent `userdel --remove` behavior with symlinked home content can be validated under known defaults.

### Risks / gotchas
- `EXPIRE` is historical; if test assumes “non-expired” accounts, this could create brittle behavior unless the test explicitly ignores/accounts for expiration.
- `SHELL=/bin/foobar` may fail in environments that validate shell existence too strictly.
- `GROUP=10` assumes a predictable group mapping in test environment; can be fragile if not fully isolated.

### Study notes
- For this test family, track where `useradd` is invoked and with which flags (`-n`, `-g`, `-m`) to see which defaults actually take effect.
- Verify whether the test asserts deletion semantics only, or also validates account fields derived from this config.
- Compare with sibling fixtures to identify which keys are varied specifically for symlink-home deletion coverage.

