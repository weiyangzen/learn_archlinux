# Research: sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/default/useradd

Source group: `group-005389-1437479b3b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used during a `newusers` failure-case test (`rename_passwd_failure`). It provides deterministic account-creation defaults so the test can exercise error handling with known inputs.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group when relevant flags are used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date (already historical).
- Commented options:
- `SKEL` (skeleton files source) is not set.
- `CREATE_MAIL_SPOOL` is not set.

### Dependencies
- Parsed by shadow tooling (`useradd`/`newusers`) via `/etc/default/useradd` semantics.
- Behavior depends on how test harness maps this fixture path into runtime config.

### Integration role
- Part of a failure-oriented test config tree under `tests/failures/newusers/.../config/etc/default/`.
- Shapes default account fields during test execution, helping isolate failure behavior from host defaults.

### Risks
- Invalid shell (`/bin/foobar`) can trigger shell-validation or login issues; good for tests, unsafe for real systems.
- Historical `EXPIRE` date may force immediate expiry/lock behavior, which can mask other failure causes.
- If fixture accidentally leaks into non-test environments, account provisioning behavior would be broken/unexpected.

### Study notes
- Compare with neighboring `newusers` failure fixtures to see which defaults are varied per scenario.
- Confirm in test code whether `-D` defaults and `/etc/default/useradd` are loaded exactly from this fixture path.
- Track whether rename/passwd failure assertions depend directly on expired account state or only on passwd file operations.

