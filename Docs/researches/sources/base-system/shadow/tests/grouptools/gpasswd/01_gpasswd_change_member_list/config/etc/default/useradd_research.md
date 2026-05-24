# Research: sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/default/useradd

Source group: `group-005748-3ec6abd916b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/01_gpasswd_change_member_list/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` grouptools test case. It provides a controlled `/etc/default/useradd` so account-creation defaults are deterministic during the test scenario.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell value to verify default propagation/handling without relying on host defaults.
- `GROUP=10`: default primary group ID when `useradd -n` behavior is involved.
- `HOME=/tmp`: forces predictable home base directory.
- `INACTIVE=12`: default days after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiry date (legacy/static test value).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Consumed by `useradd(8)` behavior inside Shadow test harness.
- Relies on test environment mounting/overriding config path as `etc/default/useradd`.
- Semantics depend on Shadow `useradd` parser and grouptools test flow.

### Integration role
Part of config input for `01_gpasswd_change_member_list`; helps isolate grouptools behavior from machine-specific defaults by pinning user creation policy values.

### Risks
- Nonexistent shell (`/bin/foobar`) can break flows if test unexpectedly validates shell existence.
- Hardcoded legacy date (`2007-12-02`) may trigger immediate-expiry logic; safe only if test expects that.
- `GROUP=10` assumes specific GID meaning may differ across distros unless fully sandboxed.
- `HOME=/tmp` may create collisions if tests run concurrently without isolation.

### Study notes
- Check whether this test actually invokes `useradd` directly or indirectly via helper scripts.
- Verify which fields are asserted in expected outputs; some values may be “noise” while others are critical to pass/fail.
- Compare with neighboring test fixtures to identify which defaults are intentionally varied for coverage.

