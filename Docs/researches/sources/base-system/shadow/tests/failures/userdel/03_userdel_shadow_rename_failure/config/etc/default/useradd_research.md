# Research: sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/default/useradd

Source group: `group-005533-db42bd35eb79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/default/useradd`

### Purpose
Fixture config for Shadow test scenarios, placed under a `userdel` failure test tree. It defines `useradd` defaults so account metadata in the test environment is deterministic, likely to shape `/etc/passwd`, `/etc/shadow`, home/mail behavior before `userdel` runs and triggers the rename-failure path.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path; helps verify tooling behavior with nonstandard defaults.
- `GROUP=10`: default primary group only when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: post-password-expiry disable window.
- `EXPIRE=2007-12-02`: explicit default account expiry date (old/static for reproducible test behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults from binary/build config apply.

### Dependencies
- Parsed by `useradd(8)` in Shadow.
- Indirectly affects subsequent `userdel` tests by controlling initial user state/files.
- Depends on test harness mounting this file at `etc/default/useradd` inside the test root.

### Integration Role
Acts as baseline account-creation policy in this failure test fixture set. It ensures user objects created during setup have predictable shell/group/home/expiry attributes, reducing noise when validating the `userdel` shadow-file rename failure behavior.

### Risks / Edge Cases
- `SHELL=/bin/foobar` may fail if tests assume executable login shell.
- Historical `EXPIRE` date can force immediate expired-account semantics, which may alter setup flows if scripts check account validity.
- `HOME=/tmp` can create collisions or cleanup sensitivity in parallel tests.
- Behavior of commented options may vary by distro/build defaults, reducing portability if harness does not normalize environment.

### Study Notes
- Verify exactly where test setup invokes `useradd` and whether it passes flags overriding these defaults.
- Check whether this fixture is consumed directly by chroot/containerized test root or copied dynamically.
- Compare with adjacent failure-case configs to identify which knobs are deliberate for this specific rename-failure path vs shared baseline noise.

