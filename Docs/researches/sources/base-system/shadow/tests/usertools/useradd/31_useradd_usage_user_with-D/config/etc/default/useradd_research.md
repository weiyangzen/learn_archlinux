# Research: sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/default/useradd

Source group: `group-007819-30334423be5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/31_useradd_usage_user_with-D/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults (`/etc/default/useradd`) used in a `shadow` test case (`31_useradd_usage_user_with-D`). It defines nonstandard baseline values so the test can verify how `useradd -D` reports/applies configured defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: Default login shell for new users in this test scenario.
- `GROUP=10`: Default primary group **when `-n` is specified** (per inline comment).
- `HOME=/tmp`: Base/default home directory location.
- `INACTIVE=12`: Days after password expiry before account disable.
- `EXPIRE=2007-12-02`: Default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton dir for home initialization)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` behavior in shadow-utils tests.
- Relies on parser support for key-value lines and date parsing for `EXPIRE`.
- Semantics depend on `useradd` flags (`-D`, `-n`, `-g`) and system/group handling in test harness.

### Integration role
- Acts as deterministic input config under test-specific `config/etc/default/useradd`.
- Likely mounted/copied into an isolated test root so `useradd` reads these defaults during usage/behavior validation.
- Supports assertions around default display and default user creation behavior in the `-D` flow.

### Risks / edge cases
- `SHELL=/bin/foobar` may not exist; if test unexpectedly performs real account creation without isolation, it can cause failures or invalid accounts.
- `EXPIRE=2007-12-02` is intentionally in the past; tests must expect expired-default behavior and avoid host-time assumptions.
- `GROUP=10` is distro/environment-sensitive; unsafe outside controlled fixture environments.
- `HOME=/tmp` can be risky if executed on a real system (shared writable path).

### Study notes
- Inline comments are important: they encode expected precedence/semantics (`-n` vs default user-private-group behavior).
- This file is less about sane production defaults and more about forcing observable, distinctive values for test assertions.
- When reading related tests, map each assertion to one of these keys to confirm parser-to-behavior wiring.

