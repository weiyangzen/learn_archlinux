# Research: sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/config/etc/default/useradd

Source group: `group-008185-ec925b80b2c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case (`43_usermod-u_reset_new_faillog_entry`).  
It overrides `/etc/default/useradd` defaults so account creation behavior is deterministic during the test.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default shell to verify config-driven shell assignment behavior.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password inactivity grace period (days) before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are intentionally commented, leaving those defaults unset in this fixture.

### Dependencies
- Parsed by `useradd(8)` from Shadow utilities.
- Behavior interacts with options passed to `useradd`/`usermod` in the surrounding test harness.
- Depends on test environment honoring this fixture as `/etc/default/useradd`.

### Integration role
- Provides controlled baseline defaults that can influence created account metadata.
- Supports validating whether later `usermod -u` operations correctly handle/reset faillog-related state without ambiguity from host defaults.

### Risks / edge cases
- `EXPIRE` is a historical date; account may be immediately expired in many runtimes, which can affect downstream assertions if tests assume active accounts.
- `SHELL=/bin/foobar` may not exist; if tests attempt login/shell validation, this can cause failures unrelated to faillog logic.
- `GROUP=10` may map differently across distros/chroots; group-name assumptions in tests can become non-portable.

### Study notes
- In this fixture, comments document `useradd` semantics clearly; key behavior hinge is when `-n` and `-g` are or are not supplied.
- To understand full effect, pair this file with the exact test script for `43_usermod-u_reset_new_faillog_entry` and check which fields are asserted after account creation/modification.

