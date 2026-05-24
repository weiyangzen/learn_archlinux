# Research: sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/default/useradd

Source group: `group-008003-f262a0d3ea74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `userdel` test case (`usergroup_not_primary`) that injects a custom `useradd` default config. It forces deterministic account defaults so the test can exercise group-deletion behavior under nonstandard user settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to verify test logic is not tied to normal `/bin/sh`/`/bin/bash`.
- `GROUP=10`: default primary group ID when `-n` is used; relevant to user/group relationship setup.
- `HOME=/tmp`: relocates default home creation target to test-safe path.
- `INACTIVE=12`: password-expiry inactivity lock window.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical/static).
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mailbox creation toggle)

### Dependencies
- Parsed by Shadow `useradd` behavior in test environment.
- Interacts with the test harness filesystem layout under `config/etc/default/`.
- Indirectly affects subsequent `userdel` expectations via how the user was created.

### Integration role
This file is part of scenario setup for `07_userdel_usergroup_not_primary`: account creation defaults influence whether user/group ownership and primary-group semantics match the case being validated before `userdel` runs.

### Risks / gotchas
- Hardcoded `EXPIRE` in the past can cause account state side effects if tests assume non-expired users.
- Nonexistent shell path (`/bin/foobar`) may break flows that validate shell existence unless test isolates that check.
- `GROUP=10` is distro-sensitive; if gid mapping differs, assumptions about group identity may drift.
- `HOME=/tmp` can collide across parallel tests if cleanup/isolation is weak.

### Study notes
- For this test, track where `useradd` is invoked and whether `-n`/`-g` are passed; that determines whether `GROUP=10` is actually used.
- Compare with sibling test configs to see which defaults are scenario-specific vs baseline.
- Validate whether failure conditions come from `useradd` fixture setup vs `userdel` logic itself.

