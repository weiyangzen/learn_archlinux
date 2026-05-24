# Research: sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/data/usermod.err

Source group: `group-007405-94dd540ffe10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/data/usermod.err`

### Purpose
Captures the expected `stderr` output for a shadow `usermod` test case where `/etc/passwd` is already lock-blocked by a stale lock file.

### Important Symbols / Configuration
- Error lines:
  - `existing lock file /etc/passwd.lock without a PID`
  - `cannot lock /etc/passwd; try again later.`
- Implies test fixture setup includes a pre-existing `/etc/passwd.lock` lacking PID metadata.

### Dependencies
- `usermod` lock-handling logic in shadow utilities.
- Test harness that compares actual `stderr` to this golden file.
- Filesystem semantics around lock files in `/etc`.

### Integration Role
- Serves as a golden-output artifact for regression testing lock contention/stale lock behavior.
- Verifies both detection detail (no PID in lock) and user-facing failure outcome (lock acquisition refusal).

### Risks
- Fragile to wording changes in `usermod` diagnostics (message text is asserted literally).
- Locale/i18n differences could break matching if tests are not forced to `C` locale.
- Path assumptions (`/etc/passwd.lock`) may be environment-sensitive in nonstandard test isolation setups.

### Study Notes
- This file alone does not show exit code expectations; pair with the surrounding test script to confirm pass criteria.
- Useful anchor for understanding shadow’s stale-lock error path and expected operator guidance (“try again later”).

