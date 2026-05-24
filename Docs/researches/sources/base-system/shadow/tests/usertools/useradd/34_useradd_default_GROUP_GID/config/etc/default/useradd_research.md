# Research: sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/config/etc/default/useradd

Source group: `group-007831-44c2ced37066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/34_useradd_default_GROUP_GID/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in Shadow’s `usertools` test suite, specifically scenario `34_useradd_default_GROUP_GID`. It defines controlled `/etc/default/useradd` values so the test can verify how `useradd` resolves defaults (especially `GROUP`) under specific flags/paths.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell value, likely intentional to prove config parsing and default propagation.
- `GROUP=10`: key setting for this case; comments indicate it is used when `-n` is specified.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: password-expiry inactivity grace period.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow `useradd(8)` behavior in tests.
- Depends on test harness mounting/feeding this file as `/etc/default/useradd` for the test run.
- Semantics rely on `useradd` flag logic (`-n`, `-g`) described in inline comments.

### Integration role
- Acts as deterministic input for a regression/behavior test around default primary group handling.
- Likely paired with assertions on created account/group IDs and default attribute application.
- Exists under test-specific config tree, not system runtime config.

### Risks / edge cases
- `EXPIRE=2007-12-02` is historically old; can force immediate-expired account behavior if exercised.
- `SHELL=/bin/foobar` may fail account usability checks if test unexpectedly validates shell existence.
- Ambiguity risk if harness does not isolate host defaults correctly; test could become environment-sensitive.
- `GROUP=10` assumes expected group-ID interpretation in the test environment.

### Study notes
- For this test, prioritize tracing `GROUP` resolution path in `useradd` when `-n` is present vs omitted.
- Verify whether this case asserts only GID choice or also side effects from `HOME`, `EXPIRE`, `INACTIVE`, and `SHELL`.
- Compare with neighboring `useradd` test cases to map full precedence: CLI flags > `/etc/default/useradd` > compiled defaults.

