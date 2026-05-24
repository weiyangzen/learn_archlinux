# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/config/etc/default/useradd

Source group: `group-007584-dc277f148f73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in the `chpasswd-PAM/07_chpasswd_usage_bad_option` test scenario.  
It provides a controlled `/etc/default/useradd` so test behavior is deterministic.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect whether code reads/applies this default.
- `GROUP=10`: fixed default primary group ID when `-n` behavior is involved.
- `HOME=/tmp`: forces a predictable default home base.
- `INACTIVE=12`: default inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical/past).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so defaults for those remain implicit.

### Dependencies
- Parsed by Shadow utilities that honor `/etc/default/useradd` (primarily `useradd`; potentially related account-management test flows).
- Depends on test harness mounting/using this file under a test root, not host `/etc`.

### Integration role
- Acts as static config input in a negative-option/usage test (`bad_option`) under `chpasswd-PAM`.
- Helps isolate CLI error-path testing from host-specific defaults by pinning known values.

### Risks
- If test isolation fails, values like `/bin/foobar`, `/tmp`, and past `EXPIRE` can cause confusing side effects.
- Future parser/format changes in Shadow could invalidate assumptions (e.g., date parsing strictness).
- Commented keys may hide regressions if test expects explicit behavior for skeleton/mail-spool creation.

### Study notes
- Verify in the corresponding test script whether this file is expected to influence `chpasswd` directly or only adjacent user creation setup.
- Check whether the test asserts parser tolerance vs. semantic use of these defaults.
- Cross-compare with other `tests/usertools/*/config/etc/default/useradd` fixtures to see which keys are varied per scenario.

