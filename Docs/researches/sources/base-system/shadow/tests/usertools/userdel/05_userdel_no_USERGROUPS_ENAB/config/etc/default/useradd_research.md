# Research: sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/default/useradd

Source group: `group-007995-74c8a60f41b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` `userdel` test scenario (`05_userdel_no_USERGROUPS_ENAB`). It supplies deterministic account-creation defaults in the test environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path to make default-shell usage visible in tests.
- `GROUP=10`: fallback primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: default inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date (static test value).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior but not active.

### Dependencies
- Parsed by `useradd(8)` from `shadow` tooling.
- Interacts indirectly with test scripts that create/remove users during `userdel` test flow.
- Assumes test harness provides controlled passwd/group/login defaults elsewhere.

### Integration role
- Serves as config input for account setup prior to deletion checks.
- In a test named around missing `USERGROUPS_ENAB`, this file helps isolate behavior by defining explicit `useradd` defaults while leaving unrelated toggles absent.

### Risks / edge cases
- `SHELL=/bin/foobar` may fail if any step requires executable shell existence rather than just metadata.
- `EXPIRE=2007-12-02` is always in the past, which can force immediate expiry semantics.
- `GROUP=10` is environment-sensitive if gid `10` maps differently across systems.
- `HOME=/tmp` can create collision/cleanup issues in parallel or poorly isolated tests.

### Study notes
- Distinguish defaults that affect `useradd` only vs settings that `userdel` actually consumes.
- Check companion test data (`login.defs`, passwd/group fixtures, test script) to confirm how `USERGROUPS_ENAB` absence is being asserted.
- Nonstandard values here are likely probes for parser/behavior visibility, not production recommendations.

