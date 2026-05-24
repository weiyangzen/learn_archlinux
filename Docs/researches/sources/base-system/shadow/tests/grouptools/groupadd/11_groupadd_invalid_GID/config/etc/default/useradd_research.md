# Research: sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/default/useradd

Source group: `group-006052-1fd0d978ae27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/config/etc/default/useradd`

### Purpose
This is a test fixture for Shadow’s `groupadd` test case (`11_groupadd_invalid_GID`). It provides a controlled `/etc/default/useradd` configuration so test behavior is deterministic and isolated from host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to prove tests are not relying on a valid login shell default.
- `GROUP=10`: default primary group used by `useradd` when applicable (`-n` behavior notes included in comments).
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: password-expiry grace period in days before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options document optional defaults:
- `SKEL` (skeleton directory)
- `CREATE_MAIL_SPOOL`

### Dependencies
- Parsed by Shadow `useradd` tooling via `/etc/default/useradd` semantics.
- Indirectly depends on test harness mounting/overlaying this path into the test environment.

### Integration role
- Lives under a `groupadd` invalid-GID scenario but configures `useradd` defaults; likely part of a shared test rootfs/config tree used across group/user tools.
- Stabilizes environment-level defaults so failures in `groupadd` invalid-GID logic are not confounded by machine-specific account defaults.

### Risks
- `EXPIRE=2007-12-02` is always in the past, which can cause account-creation side effects if `useradd` paths are exercised unexpectedly.
- `SHELL=/bin/foobar` may trigger failures in any code path that validates shell existence.
- Coupling risk: if tests implicitly rely on modern defaults, this intentionally odd fixture can cause brittle behavior outside its intended scenario.

### Study notes
- Treat this as fixture data, not production guidance.
- When debugging `groupadd` test failures, verify whether `useradd`-related setup code touches this file and introduces unrelated breakage.
- Compare with sibling test fixtures to confirm which defaults are intentionally varied per scenario.

