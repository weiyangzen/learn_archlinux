# Research: sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/default/useradd

Source group: `group-007783-e876c2bbc16e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in Shadow’s test suite (`22_useradd_usage-p_invalid2`). It supplies deterministic `/etc/default/useradd` values so the test can verify behavior independent of host defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`
  - Intentionally nonstandard shell path; likely used to force/observe validation or fallback behavior.
- `GROUP=10`
  - Default primary group when `-n` is used.
- `HOME=/tmp`
  - Default home base directory for created users.
- `INACTIVE=12`
  - Days after password expiry before account disable.
- `EXPIRE=2007-12-02`
  - Default account expiry date (fixed historical date for reproducibility).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by Shadow `useradd(8)` logic that reads `/etc/default/useradd`.
- Depends on test harness mounting/using this fixture path as effective config.
- Semantics rely on `useradd` option interactions (`-n`, default-group behavior, expiry handling).

### Integration role
- Provides controlled defaults for a specific usage/invalid-input test case.
- Helps isolate option parsing/validation behavior from distro/runtime config differences.

### Risks / edge cases
- If test harness does not correctly redirect config lookup, results may vary by host `/etc/default/useradd`.
- Nonexistent shell (`/bin/foobar`) can trigger failures unrelated to the target assertion if the test scope is narrow.
- Hardcoded expired date may make tests brittle if behavior differs across time-handling implementations.

### Study notes
- Correlate this fixture with the matching test script/assertions in `22_useradd_usage-p_invalid2` to confirm which field is actually under test.
- Verify whether `SHELL` invalidity is intentional for this case or incidental inherited fixture content.
- Check Shadow source parsing order (CLI args vs defaults file) to understand expected precedence in this test.

