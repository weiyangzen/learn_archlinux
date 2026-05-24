# Research: sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/default/useradd

Source group: `group-007420-e47b177d2408`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usertools` test case (`28_usermod-c_locked_group`) that overrides `/etc/default/useradd` defaults.  
It provides deterministic, non-production defaults so `useradd`/related tooling behavior can be validated under controlled settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Intentionally unusual default shell to verify config-driven shell assignment paths.
- `GROUP=10`
  - Sets fallback default group ID when relevant flags are used (`-n` noted in comments).
- `HOME=/tmp`
  - Default home base directory for created accounts in this test context.
- `INACTIVE=12`
  - Password inactivity grace period before account disable.
- `EXPIRE=2007-12-02`
  - Fixed account expiry date; useful for expiry-handling test logic.
- Commented options:
  - `SKEL` and `CREATE_MAIL_SPOOL` are documented but disabled here.

### Dependencies
- Consumed by Shadow utilities that parse `/etc/default/useradd` (primarily `useradd`, potentially user-management flows touched by `usermod` tests).
- Depends on parser support for key/value defaults and date format handling.

### Integration role
- Acts as test-local policy input under `tests/usertools/.../config/etc/default/useradd`.
- Helps ensure the test run is isolated from host system defaults and can assert behavior around locked group / user modification scenarios with known baseline account defaults.

### Risks
- Values are intentionally unrealistic (`/bin/foobar`, stale `EXPIRE` date); accidental reuse outside test scope would break real account creation.
- Ambiguity around `GROUP` comment/flag semantics can cause misread expectations if test logic and comments diverge.
- Date parsing assumptions (`YYYY-MM-DD`) may be locale/parser sensitive if implementation changes.

### Study notes
- Treat this as fixture data, not recommended system configuration.
- When reading adjacent tests, track which fields are actually asserted; some defaults may be present only to guard against environment leakage.
- Verify whether `usermod` paths indirectly rely on `useradd` defaults in this specific test, or whether this file is primarily setup scaffolding.

