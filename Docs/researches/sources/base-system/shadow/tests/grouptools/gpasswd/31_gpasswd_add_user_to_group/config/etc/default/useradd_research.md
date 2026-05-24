# Research: sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/default/useradd

Source group: `group-005860-ef9f38d71ffb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/31_gpasswd_add_user_to_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` test scenario (`31_gpasswd_add_user_to_group`) that injects a custom `/etc/default/useradd`.  
It defines non-default account creation parameters so tests can verify behavior under explicit policy values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: sets default login shell to an intentionally unusual path.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate optional behaviors not enabled here:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by `useradd(8)` semantics from Shadow tools.
- Indirectly affects `gpasswd` test flow by shaping users/groups created during setup.
- Relies on test harness mounting/using this file as `/etc/default/useradd` in test environment.

### Integration role
This file is configuration input, not executable logic.  
In this test suite, it helps ensure group/user operations are validated against deterministic, non-system-default values, reducing dependence on host distro defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may fail account setup or later login-related checks if test assumptions expect a valid shell.
- `EXPIRE=2007-12-02` is in the past; new users may be immediately expired, potentially affecting tests not explicitly handling expiration.
- `HOME=/tmp` can cause collisions/cleanup issues in shared test environments.
- `GROUP=10` assumes that GID exists and maps consistently in the test context.

### Study notes
- Verify which code path in the test uses `useradd -n`; otherwise `GROUP` may be irrelevant.
- Check whether this fixture is meant to provoke failure/edge handling versus normal success.
- Compare with neighboring test fixtures to see which keys are intentionally varied per scenario.

