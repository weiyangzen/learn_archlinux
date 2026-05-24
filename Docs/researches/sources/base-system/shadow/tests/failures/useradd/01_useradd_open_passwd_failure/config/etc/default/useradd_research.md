# Research: sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/default/useradd

Source group: `group-005464-1ef21a04c5d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in a **failure-path** test (`01_useradd_open_passwd_failure`).  
It provides a controlled `/etc/default/useradd` so the test can run with known defaults while validating behavior when passwd-file handling fails.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure defaults are read from fixture rather than host config.
- `GROUP=10`: default group id when `-n` behavior relies on config.
- `HOME=/tmp`: default base home directory for created accounts.
- `INACTIVE=12`: password inactivity grace period (days).
- `EXPIRE=2007-12-02`: explicit account expiry date (old/static date in fixture).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation)

### Dependencies
- Consumed by `useradd(8)` parsing logic for `/etc/default/useradd`.
- Used by the shadow test harness under `tests/failures/...` with a fixture-root `config/etc/default/useradd`.
- Interacts indirectly with account database operations (`/etc/passwd`, group handling), though this test’s target is passwd-open failure.

### Integration role
- Acts as deterministic input for the failure test environment.
- Helps isolate host-machine variability by pinning useradd defaults inside test config.
- Supports reproducibility across CI/local runs for this specific failure scenario.

### Risks / gotchas
- Nonexistent shell (`/bin/foobar`) could trigger extra failures if test setup accidentally validates shell existence.
- `EXPIRE=2007-12-02` may cause date-related behavior if the code path unexpectedly evaluates expiration during test.
- `HOME=/tmp` can be risky if tests are not fully sandboxed (possible collisions/cleanup issues).

### Study notes
- Compare with the corresponding test script/assertions to confirm which fields are actually asserted vs. just fixture noise.
- Check whether failure reason is strictly passwd file open error, or whether default parsing can mask/precede that failure.
- Verify test harness isolation model (chroot/tmpdir) to ensure `/tmp` and fake shell do not leak side effects.

