# Research: sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/default/useradd

Source group: `group-005476-61246cb4b261`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/04_useradd_open_gshadow_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults in a **failure-path** test (`open_gshadow_failure`). It provides deterministic `/etc/default/useradd` values so the test runs with known account-creation defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path; likely fixture-specific to avoid host defaults leaking into behavior.
- `GROUP=10`: default group used when `-n` is passed (per comments).
- `HOME=/tmp`: default parent home directory for new users.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so built-in/default behavior applies for those.

### Dependencies
- Consumed by `useradd(8)` logic during account creation.
- Semantics depend on Shadow’s parsing of `/etc/default/useradd`.
- Interacts indirectly with group/shadow handling code paths under test.

### Integration role in this test
- Supplies stable baseline defaults while the scenario targets **gshadow open failure**.
- Helps isolate test behavior from distro/host `/etc/default/useradd` differences.

### Risks / edge cases
- `SHELL=/bin/foobar` could create secondary failures if shell validation is strict in the tested path.
- Historical `EXPIRE` date may force immediate-expired-account behavior in some flows, potentially confounding assertions unrelated to gshadow open.
- Commented keys (`SKEL`, mail spool) mean behavior can vary if code defaults change across versions.

### Study notes
- Verify whether this case asserts only gshadow-open error handling or also validates side effects from defaults parsing.
- Compare with neighboring failure fixtures to see which keys are intentionally varied versus copied boilerplate.
- If debugging flaky failures, check whether shell/expire defaults are influencing early exits before gshadow handling.

