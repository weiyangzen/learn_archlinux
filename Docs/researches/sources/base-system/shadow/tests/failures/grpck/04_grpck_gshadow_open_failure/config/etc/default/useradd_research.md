# Research: sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/default/useradd

Source group: `group-005337-6c6aec74cdd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/04_grpck_gshadow_open_failure/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s failure-case test suite (`grpck` / `gshadow_open_failure`).  
It provides a synthetic `/etc/default/useradd` so test execution is isolated from host defaults and can exercise deterministic behavior.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure tests do not rely on valid interactive shell defaults.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base for created users in this fixture.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute expiry date (historical/past).
- Optional but commented:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by Shadow tools that honor `/etc/default/useradd` semantics (notably `useradd`, indirectly affecting account/group state setup in tests).
- Depends on surrounding test fixture layout under `config/etc/...` being mounted/copied into the test root.

### Integration role
- Part of a failure-focused test case tree (`tests/failures/...`), so values are likely chosen for control and edge behavior rather than realism.
- Contributes baseline account-creation defaults that may influence preconditions before `grpck` checks gshadow handling.

### Risks / gotchas
- `SHELL=/bin/foobar` can break assumptions if a test unexpectedly tries to exec login shells.
- `EXPIRE=2007-12-02` is always in the past; behavior can vary if code paths are date-sensitive.
- Hardcoded `GROUP=10` may be invalid in minimal fixture passwd/group datasets unless explicitly provided.

### Study notes
- Compare with sibling fixtures in `tests/failures/*/config/etc/default/useradd` to identify which fields are varied per scenario.
- Verify whether this file is consumed directly by `grpck` path or only by setup utilities invoked by the test harness.
- Track how test harness constructs chroot/test root to confirm this file overrides host `/etc/default/useradd` reliably.

