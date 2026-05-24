# Research: sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/default/useradd

Source group: `group-007540-deff0627dd14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usertools` test case `58_userdel_locked_shadow`.  
It overrides `/etc/default/useradd` defaults so account creation behavior in the test is deterministic and non-production-like.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: forces a nonstandard default shell.
- `GROUP=10`: sets fallback primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for new users.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options indicate supported knobs but intentionally unused in this fixture:
  - `SKEL`
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Parsed by Shadow’s `useradd(8)` implementation.
- Behavior is meaningful only in a test environment where this file is injected/mounted as `/etc/default/useradd`.
- Relies on test harness expectations around user/group defaults and account aging metadata.

### Integration Role
- Provides controlled defaults likely consumed before/around account deletion logic in `58_userdel_locked_shadow`.
- Helps ensure that user records include known shell/home/aging fields, reducing variability across host systems.

### Risks / Gotchas
- `EXPIRE=2007-12-02` is always in the past for modern runs; this can intentionally create expired accounts but may confuse debugging if not recognized as fixture data.
- `SHELL=/bin/foobar` may be nonexistent; valid for metadata tests, but unsuitable if login shell executability is asserted.
- `HOME=/tmp` can cause overlap or cleanup side effects if tests are not isolated.
- `GROUP=10` is distro/environment-sensitive unless test image guarantees that GID mapping.

### Study Notes
- In Shadow tests, treat this file as scenario data, not recommended defaults.
- When interpreting failures, check whether defaults here are being applied versus CLI flags (CLI options may override these values).
- For portability analysis, focus on assumptions about GID 10 and legacy/past expiry date handling.

