# Research: sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/config/etc/default/useradd

Source group: `group-005521-22d5c5082d98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults, scoped to a failure scenario (`15_username_rename_subgid_failure`). It provides a controlled `/etc/default/useradd` so the test can validate behavior under non-default account-creation settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing how defaults propagate and whether invalid shell defaults affect failure paths.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: overrides normal `/home` behavior for deterministic test filesystem layout.
- `INACTIVE=12`: post-password-expiry disable window.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical/past), likely to trigger specific account-state handling.
- Commented but relevant toggles:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mailbox creation side effect)

### Dependencies
- Parsed by shadow’s `useradd` logic reading `/etc/default/useradd`.
- Interacts with test harness-provided filesystem under `config/etc/default/...`.
- Depends on option semantics of `useradd` flags (`-n`, `-g`) and account metadata handling (expiry/inactive fields).

### Integration role
Acts as an input control surface for this failure test: it shapes baseline account defaults so the test can isolate username/subgid rename failure behavior while holding environment assumptions stable.

### Risks / edge cases
- `SHELL=/bin/foobar` may cause failures unrelated to subgid rename if shell validation is strict in the tested path.
- `EXPIRE=2007-12-02` can introduce time-dependent behavior (already expired accounts) if code path checks current date.
- `GROUP=10` assumes that GID handling in the fixture environment is consistent; missing/conflicting group definitions could skew failure cause.

### Study notes
- In analysis of this test case, separate failures caused by subgid rename logic from failures caused by expired accounts or invalid shell defaults.
- Verify whether the test explicitly expects parsing/use of `INACTIVE`/`EXPIRE`, or only needs them as background noise for regression coverage.

