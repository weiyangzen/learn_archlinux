# Research: sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/default/useradd

Source group: `group-007056-d71df62203d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config/etc/default/useradd`

### Purpose
This file is a **test fixture** for `useradd` defaults in the `shadow` test case `20_useradd_locked_subgid`. It overrides `/etc/default/useradd` values so the test runs with controlled, non-system defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify default propagation rather than shell validity assumptions.
- `GROUP=10`: sets fallback default group used with `-n` behavior paths.
- `HOME=/tmp`: forces default home base for deterministic test outcomes.
- `INACTIVE=12`: sets post-password-expiry disable window.
- `EXPIRE=2007-12-02`: fixed account expiry date, likely to exercise expiry handling logic.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so behavior should fall back to built-in or other config defaults.

### Dependencies
- Parsed by `useradd(8)` from the `shadow` suite.
- Behavior interacts with CLI flags (`-n`, `-g`, etc.) and account/subid creation logic used in this test directory.
- Depends on test harness mounting/pointing config under `config/etc/default/useradd`.

### Integration role
This fixture provides deterministic defaults for a specific subid/useradd scenario (`locked_subgid`) so test assertions can validate how account creation and related metadata behave under explicit defaults.

### Risks
- Changing values can silently invalidate expected test outputs.
- Nonexistent shell (`/bin/foobar`) may trigger failures if code path starts validating executable presence.
- Hardcoded old `EXPIRE` date can make behavior time-sensitive depending on how expiry checks are implemented.
- `GROUP=10` assumes group semantics in test environment; mismatches can cause false negatives.

### Study notes
- Cross-check with this test’s expected outputs/assert scripts to see which keys are actually asserted.
- Verify whether the test cares about default parsing only, or downstream effects (home dir creation, expiry state, subgid assignment behavior).
- If refactoring, keep this file’s “unusual” values unless corresponding assertions are updated.

