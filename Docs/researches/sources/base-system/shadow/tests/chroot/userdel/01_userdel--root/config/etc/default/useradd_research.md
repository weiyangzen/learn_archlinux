# Research: sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config/etc/default/useradd

Source group: `group-004774-edb02c428255`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside the `userdel --root` chroot test environment.  
It makes account-creation behavior deterministic during test setup by overriding `/etc/default/useradd`.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional to verify config propagation rather than real login usability.
- `GROUP=10`: default primary group only when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical, deterministic).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented reference options (not active).

### Dependencies
- Consumed by Shadow’s `useradd` implementation and related account-management tools in the same chroot.
- Effective only if test scripts/tooling actually invoke `useradd` without overriding these flags on CLI.

### Integration role
Although this is under a `userdel` test, it shapes the preconditions of users that may be created before deletion checks run.  
It helps ensure reproducible account metadata within the chrooted test root.

### Risks / edge cases
- `SHELL=/bin/foobar` may break login-shell assumptions in unrelated test steps if executability is required.
- Static past `EXPIRE` date can immediately create expired accounts, affecting behavior if tests assume active users.
- Semantics of `GROUP` depend on `-n`; if setup scripts use different flags, this setting may be irrelevant.

### Study notes
- In this fixture, focus on *default-resolution behavior* rather than real-world safe defaults.
- For debugging failures, compare effective `useradd` CLI flags first; many defaults here are bypassed when explicit options are passed.

