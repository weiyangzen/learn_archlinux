# Research: sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/default/useradd

Source group: `group-007472-21900e088c33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config/etc/default/useradd`

### Purpose
This is a test fixture for Shadow’s user tools test `41_usermod_-d_invalid_shell`. It provides a controlled `useradd` defaults file so the test can exercise behavior when the default shell is invalid (`/bin/foobar`).

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: Intentionally invalid shell path; likely the key trigger for this test scenario.
- `GROUP=10`: Default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: Default home base directory for created users.
- `INACTIVE=12`: Password inactivity timeout after expiry.
- `EXPIRE=2007-12-02`: Default account expiration date (fixed historical value for deterministic tests).
- Commented knobs:
- `SKEL` (skeleton files source)
- `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow account-management tooling (`useradd` semantics) within the test harness.
- Depends on parser behavior for `/etc/default/useradd` key-value format.
- Interacts indirectly with system account defaults, shell validation logic, and group/home handling code paths.

### Integration Role
- Serves as test-local config under `tests/usertools/.../config/etc/default/useradd`, indicating the test likely overlays this file into an isolated environment.
- Ensures reproducible defaults independent of host `/etc/default/useradd`.
- Supports validation of how `usermod`/related flows react when baseline defaults contain an invalid shell.

### Risks / Edge Cases
- If test isolation is incomplete, host defaults could leak in and mask failures.
- Hardcoded legacy values (`EXPIRE=2007-12-02`, `GROUP=10`) may behave differently if code paths became stricter about date/group validity.
- Invalid shell handling may vary if shell existence checks are bypassed in some paths, reducing test sensitivity.

### Study Notes
- Confirm in the corresponding test script which commands read this file directly (`useradd`, `usermod`, or helper wrappers).
- Track whether failure expectation is on user creation, modification, or warning-only behavior.
- Compare with neighboring test fixtures to identify which variable changes are essential versus boilerplate.

