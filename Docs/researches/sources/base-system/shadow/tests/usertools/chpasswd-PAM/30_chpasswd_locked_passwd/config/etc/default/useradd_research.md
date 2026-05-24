# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/30_chpasswd_locked_passwd/config/etc/default/useradd

Source group: `group-007664-310a615aece2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/30_chpasswd_locked_passwd/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `chpasswd-PAM` scenario (`30_chpasswd_locked_passwd`) that overrides `useradd(8)` defaults. It creates a controlled baseline for account creation behavior during the test, especially around password/account aging fields and default account metadata.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to verify that test logic is not coupled to a real interactive shell.
- `GROUP=10`: default group used with `useradd -n`; affects primary group behavior in specific invocation modes.
- `HOME=/tmp`: default home base path for created test users.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical/past), likely to force deterministic expiry-state behavior.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) indicate defaults are intentionally left unset for this test.

### Dependencies
- Consumed by Shadow `useradd` as `/etc/default/useradd` in the test environment.
- Indirectly impacts `chpasswd`/PAM test outcomes through account properties established at user creation time.
- Depends on test harness mounting/copying this config into an isolated rootfs/chroot-like environment.

### Integration role
This file is part of the per-test config overlay under `tests/usertools/chpasswd-PAM/.../config`. It helps reproduce a specific account state before `chpasswd` runs, so lock/expiry/PAM behavior can be validated consistently.

### Risks
- `SHELL=/bin/foobar` may fail in environments that validate shell existence strictly, causing false negatives if test assumptions differ.
- Fixed past `EXPIRE` date can make behavior highly sensitive to timezone/date parsing differences or implementation changes.
- `HOME=/tmp` may collide with environment policies (tmp cleanup, permissions) in stricter CI sandboxes.
- If reused outside isolated tests, these defaults are unsafe/nonproduction.

### Study notes
- Compare with neighboring `chpasswd-PAM` test cases to see which fields are varied to trigger lock/expiry paths.
- Trace where test users are created (`useradd` flags) to confirm whether `GROUP=10` and `-n` semantics are actually exercised.
- Check whether assertions target PAM auth failure, account expiry, or password-change refusal to map config-to-outcome precisely.

