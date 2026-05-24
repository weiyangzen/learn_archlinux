# Research: sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/default/useradd

Source group: `group-007715-b611d2d0452e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/default/useradd`

### Purpose
This is a **test fixture** for `useradd(8)` defaults, scoped to a specific test case (`05_useradd_usage-b_invalid1`). It provides controlled `/etc/default/useradd` values so the test can verify `useradd` behavior under non-standard/invalid defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Intentionally suspicious/nonexistent shell path; likely central to this negative/validation scenario.
- `GROUP=10`
  - Default group ID when `-n` is used.
- `HOME=/tmp`
  - Default base home directory.
- `INACTIVE=12`
  - Days after password expiry before account disable.
- `EXPIRE=2007-12-02`
  - Default account expiration date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL`
  - Present as commented options; not active in this fixture.

### Dependencies
- Consumed by `shadow`’s `useradd` implementation during test execution.
- Depends on test harness mounting/copying this file into a test root as `/etc/default/useradd`.
- Runtime behavior may also depend on existence of referenced system entities (e.g., shell path, group ID) in the test environment.

### Integration role
- Part of repo’s `shadow/tests/usertools/useradd/.../config` tree, which appears to provide per-test filesystem config overlays.
- Supports deterministic reproduction of edge-case defaults without modifying host system config.

### Risks / caveats
- `SHELL=/bin/foobar` can trigger failures unrelated to target assertion if test setup doesn’t isolate expectations.
- `EXPIRE=2007-12-02` may force immediate expiration logic and affect outcomes broadly.
- `GROUP=10` may not map consistently across distros/environments unless test root defines it.
- `HOME=/tmp` may create side effects if test isolation is weak.

### Study notes
- Compare this fixture against sibling test configs (especially non-`invalid1` variants) to identify exactly which key is intended to drive the failure path.
- Trace assertions in the corresponding test script to confirm whether shell validation, base dir usage (`-b`), or expiration handling is the primary target.

