# Research: sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/default/useradd

Source group: `group-007767-fc48f02e7210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` tests, specifically scenario `18_useradd_usage-f_no_shadow_file`. It provides a synthetic `/etc/default/useradd` so the test can verify how `useradd` consumes defaults when shadow-related state is missing or altered.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell to make fallback/usage behavior observable.
- `GROUP=10`: default group ID used when `-n` path applies (per comments).
- `HOME=/tmp`: overrides default home base directory for created users.
- `INACTIVE=12`: default inactive days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented knobs kept for completeness but inactive in this fixture:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd(8)` logic in the `shadow` codebase.
- Semantics depend on command-line flags (`-n`, `-g`, etc.) and other account files (`/etc/passwd`, `/etc/group`, optional shadow files).

### Integration role in tests
- Acts as deterministic input under `tests/usertools/useradd/.../config/etc/default/useradd`.
- Supports assertions that `useradd` reads defaults from this file rather than host system defaults.
- The extreme values (`/bin/foobar`, old `EXPIRE`) are signal values for test verification.

### Risks / edge cases
- Date `2007-12-02` is historically old; if logic compares against current date, behavior may vary by test expectations.
- Nonexistent shell path (`/bin/foobar`) may trigger validation differences across build/runtime options.
- Group semantics are subtle (`-n`/`-g` interaction); misreading could cause false assumptions in test interpretation.

### Study notes
- This file is a fixture, not production policy.
- When reading related tests, track exactly which options are passed to `useradd`; defaults here are only applied in specific branches.
- Cross-check with nearby test scripts to confirm which fields are expected to be honored vs ignored in this scenario.

