# Research: sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/data/passwd

Source group: `group-005080-158ce807b2be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/18_pwunconv_user_not_in_shadow/data/passwd`

### Purpose
Fixture `passwd` input for a Shadow `convtools` test case named `18_pwunconv_user_not_in_shadow`; it defines account records used to validate conversion behavior when at least one `passwd` user is not represented in `shadow`.

### Important symbols / configuration
- Format is standard `/etc/passwd`: `name:passwd:uid:gid:gecos:home:shell`.
- Password field variants present:
  - `x` (`foo`) => password expected in `/etc/shadow`.
  - `!` (`Debian-exim`) => locked account marker.
  - `*` (many system users) => non-login/system placeholders.
  - `$1$...` (`root`) => inline hash (MD5-crypt style), not shadow-split.
- Key test-triggering record is likely `foo:x:1000:1000:::/bin/false` (normal UID, `x` marker, but shell disabled).

### Dependencies
- Consumed by Shadow test harness/scripts for `pwunconv` conversion tests.
- Semantically depends on a companion `shadow` fixture (not shown) to create the “user not in shadow” condition.
- Depends on libc/NSS-style passwd parsing rules (colon-separated, fixed field order).

### Integration role
- Acts as canonical source-account table for this scenario.
- Provides a mix of system accounts + one regular account (`foo`) to test edge handling in conversion logic.

### Risks / edge cases
- Mixed password marker styles (`hash`, `x`, `*`, `!`) can expose parser/logic branch bugs.
- If test logic assumes all `x` users exist in shadow, `foo` should force an error/warning path; behavior may vary by implementation.
- Static UID/GID and distro-flavored service accounts could make fixture assumptions brittle across environments if tests are not isolated.

### Study notes
- Confirm expected outcome for missing-shadow user (`foo`) in this specific test (`exit code`, diagnostics, rewritten files).
- Inspect paired `shadow` fixture and assertion script to verify whether failure, skip, or recovery behavior is intended.
- Check whether root inline hash is intentionally preserved or normalized during conversion paths.

