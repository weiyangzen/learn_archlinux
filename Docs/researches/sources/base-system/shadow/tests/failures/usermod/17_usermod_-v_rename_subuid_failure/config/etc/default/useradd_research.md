# Research: sources/base-system/shadow/tests/failures/usermod/17_usermod_-v_rename_subuid_failure/config/etc/default/useradd

Source group: `group-005650-39da389c824d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/17_usermod_-v_rename_subuid_failure/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` failure case (`-v` + rename + subuid failure path).  
It provides deterministic `useradd(8)` defaults so account-related side effects during test setup are controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell; helps detect whether defaults are consumed vs. overridden.
- `GROUP=10`: fixed default primary group when `-n` behavior applies.
- `HOME=/tmp`: forces user homes into a disposable location.
- `INACTIVE=12`: password inactivity lockout window.
- `EXPIRE=2007-12-02`: fixed account expiration date (historical/static for deterministic behavior).
- Commented options:
  - `SKEL` (skeleton dir) disabled.
  - `CREATE_MAIL_SPOOL` disabled.

### Dependencies
- Parsed by Shadow utilities (`useradd`, indirectly relevant to `usermod` test setup).
- Depends on test harness placing this file under `config/etc/default/useradd` and wiring utilities to read that config root (typically via chroot/test env redirection).

### Integration role
- Acts as environment control for the failure test case.
- Ensures account defaults (shell/home/expiry/group) are predictable while exercising `usermod` rename/subuid failure logic, preventing host defaults from influencing results.

### Risks
- Hardcoded legacy expiry date (`2007-12-02`) can trigger account-expired behavior unexpectedly if a test path starts validating account state.
- Nonexistent shell (`/bin/foobar`) may break flows that validate shell existence, which is useful for detection but can cause unrelated failures.
- If harness misroutes config lookup, test may silently use host `/etc/default/useradd`, reducing reproducibility.

### Study notes
- For debugging this failure suite, first confirm this fixture is actually loaded by the tested binary.
- Correlate with test assertions around rename/subuid rollback to separate true subuid failure behavior from fixture-induced account-state failures.


