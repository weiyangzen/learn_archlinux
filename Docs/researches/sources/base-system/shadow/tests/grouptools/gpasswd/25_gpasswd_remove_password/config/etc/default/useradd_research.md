# Research: sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/default/useradd

Source group: `group-005836-cdfef8d92b57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside the `gpasswd` test scenario (`25_gpasswd_remove_password`). It defines deterministic account-creation defaults in the test environment rather than relying on host system policy.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell value.
- `GROUP=10`: fixed default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by Shadow’s `useradd` implementation via `/etc/default/useradd`.
- Indirectly tied to test setup scripts that create users/groups before running `gpasswd` assertions.

### Integration role
- Provides stable, explicit defaults for test-created users in this test tree.
- Helps isolate behavior from distro/CI host defaults, which is important for reproducible grouptool tests.

### Risks / edge cases
- `SHELL=/bin/foobar` may be invalid on many systems; useful for robustness testing but risky if tests assume a usable shell.
- `EXPIRE=2007-12-02` is far in the past; can create already-expired accounts if this default is applied.
- `HOME=/tmp` can cause cross-test interference if cleanup is weak.
- `GROUP=10` assumes specific GID semantics that may not match all environments unless fully namespaced by the harness.

### Study notes
- Verify whether this file is used directly by this specific `gpasswd` test or only by shared account-setup helpers.
- Trace how the harness stages `config/etc/default/useradd` into runtime rootfs/chroot.
- Check whether any assertions depend on expired/inactive account state versus only group password behavior.

