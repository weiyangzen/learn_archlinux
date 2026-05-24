# Research: sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/default/useradd

Source group: `group-006036-405988b9728d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s default `useradd` configuration, placed under a `groupadd` test case (`-f` with existing GID). It provides deterministic `/etc/default/useradd` defaults so tool behavior is exercised against known non-default values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path to verify config parsing/propagation rather than real shell validity.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: nonstandard home base for easy isolation in tests.
- `INACTIVE=12`: default inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute expiry date (historical/past), useful for predictable account-expiry behavior.
- Commented options:
  - `SKEL` (skeleton dir)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

### Dependencies
- Consumed by Shadow account-management tooling that reads `/etc/default/useradd` (primarily `useradd` logic).
- Semantics depend on option interactions documented in comments (`-n`, `-g` behavior).
- Indirectly relevant to group behavior via `GROUP` default and user/group creation coupling.

### Integration role
- Acts as environment input within a grouped test scenario for `groupadd`, likely to ensure surrounding account defaults don’t introduce nondeterminism.
- Supports repository-wide test harness pattern where command behavior is validated using explicit config fixtures rather than host defaults.

### Risks
- Path/value realism risk: `SHELL=/bin/foobar` and old `EXPIRE` can fail in environments that validate existence/date semantics more strictly than expected.
- Cross-test contamination risk if fixture is reused globally instead of per-test sandboxing.
- Time-sensitive behavior could drift if tools interpret past expiration differently across versions.

### Study notes
- The comments encode expected `useradd` option precedence; they are part of the test intent, not just documentation.
- Even in a `groupadd` case, `useradd` defaults matter because user/group lifecycle code paths are often coupled in Shadow tests.
- Keep an eye on whether the test asserts parsing only vs. operational effects (e.g., account expiry, default group assignment).

