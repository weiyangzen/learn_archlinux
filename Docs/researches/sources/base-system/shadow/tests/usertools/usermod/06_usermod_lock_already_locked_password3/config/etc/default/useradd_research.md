# Research: sources/base-system/shadow/tests/usertools/usermod/06_usermod_lock_already_locked_password3/config/etc/default/useradd

Source group: `group-008038-d9c401859055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/06_usermod_lock_already_locked_password3/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside a `usermod` test scenario. It seeds deterministic account-creation defaults so test setup users have predictable attributes before `usermod` behavior is validated.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify config parsing/propagation rather than real login viability.
- `GROUP=10`: default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: inactivity grace days after password expiration.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/static for test determinism).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented reference knobs.

### Dependencies
- Consumed by `useradd` default-loading logic (`/etc/default/useradd` semantics).
- Indirectly affects downstream `usermod` tests by shaping initial user records created during test setup.

### Integration role
This file is part of the per-test isolated `config/etc/default` tree, not host system config. It helps keep the test hermetic by overriding baseline account defaults inside the test environment.

### Risks / edge cases
- `SHELL=/bin/foobar` may break tests if a step requires executing the login shell rather than only storing it.
- `EXPIRE=2007-12-02` can cause immediate-expiry behavior in modern runtime dates; safe only if test expects/ignores that.
- `GROUP=10` assumes that GID mapping is controlled in the test sandbox.

### Study notes
- For failures in this test group, first confirm whether user creation step inherited these defaults.
- Distinguish failures caused by `usermod` lock logic from preexisting account state introduced by `INACTIVE/EXPIRE/SHELL`.


