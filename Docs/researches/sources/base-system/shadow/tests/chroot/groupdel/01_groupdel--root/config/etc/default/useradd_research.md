# Research: sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config/etc/default/useradd

Source group: `group-004696-b263bd2ac87c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config/etc/default/useradd`

### Purpose
Test-fixture copy of `/etc/default/useradd` inside a chroot test root for `groupdel --root` scenarios. It defines deterministic account-creation defaults for commands that read this file.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references only.

### Dependencies
- Parsed by `useradd(8)` from shadow tools.
- Semantics depend on shadow’s default-file parser and account-creation logic.
- Not directly a `groupdel` config file, but part of the same test root environment.

### Integration role
Provides a controlled `/etc/default/useradd` in the chroot fixture so any test step invoking account creation gets predictable values. In a `groupdel --root` suite, this helps ensure root-path isolation and avoids host config leakage.

### Risks / edge cases
- `SHELL=/bin/foobar` may fail if a test expects shell existence/validation.
- `EXPIRE=2007-12-02` is long expired; tests using it may create immediately expired accounts.
- `GROUP=10` is distro-assumptive and may not match all fixture expectations unless fully isolated.

### Study notes
- Confirm whether this specific test actually runs `useradd`; if not, this file is likely environmental completeness.
- Check neighboring fixture files (`login.defs`, passwd/group seeds, test script) to see which defaults are asserted vs incidental.

