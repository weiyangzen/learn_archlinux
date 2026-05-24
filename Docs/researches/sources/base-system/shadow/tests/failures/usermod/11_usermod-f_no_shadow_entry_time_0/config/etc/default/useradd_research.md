# Research: sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/default/useradd

Source group: `group-005626-3ab1e816e8a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` failure-case tests: provides `/etc/default/useradd` defaults used when account tools (`useradd`/possibly `usermod` paths in test setup) read baseline account-creation policy.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to surface handling of invalid/default shell data.
- `GROUP=10`: default primary group when `-n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed historical expiry date, useful for deterministic time-related behavior.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Parsed by shadow utilities that honor `/etc/default/useradd`.
- Behavior depends on surrounding test harness filesystem layout (`config/etc/default/useradd` being injected/mounted into test root).

### Integration role
- Supplies deterministic policy inputs for the `11_usermod-f_no_shadow_entry_time_0` failure scenario.
- Works as environment configuration, not executable logic; it shapes command behavior indirectly.

### Risks / edge cases
- Hardcoded past `EXPIRE` can force immediate-expiry semantics and may hide non-time-related regressions.
- Invalid `SHELL` path may trigger failures unrelated to the targeted `usermod -f` condition if test isolation is weak.
- `HOME=/tmp` could interact with host/tmp permissions if sandboxing/chroot is misconfigured.

### Study notes
- For this test family, verify exactly which keys are read during `usermod -f` execution vs only during `useradd`.
- Cross-check nearby fixtures to see whether `EXPIRE`/`INACTIVE` values are intentionally varied to isolate the “no shadow entry time 0” condition.

