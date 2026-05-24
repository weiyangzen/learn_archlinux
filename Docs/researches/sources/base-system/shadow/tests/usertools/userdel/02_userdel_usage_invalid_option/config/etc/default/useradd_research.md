# Research: sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/default/useradd

Source group: `group-007983-64660c970478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/config/etc/default/useradd`

### Purpose
This is a test fixture for Shadow’s `usertools/userdel` test case `02_userdel_usage_invalid_option`. It provides a controlled `/etc/default/useradd` file so the test environment has deterministic `useradd` defaults while exercising `userdel` argument parsing/error behavior.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful to ensure tests do not depend on a real default shell.
- `GROUP=10`: fixed default primary group ID when `-n` behavior is involved.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: post-password-expiry disable delay.
- `EXPIRE=2007-12-02`: static account expiry date (historical, deterministic).
- Commented knobs:
- `SKEL` (skeleton files source).
- `CREATE_MAIL_SPOOL` (mail spool creation toggle).

### Dependencies
- Consumed by Shadow tooling that reads `/etc/default/useradd` semantics (primarily `useradd` and related test harness setup).
- Relies on test harness mounting/copying this file into the test rootfs/config path.

### Integration role
- Acts as environment input, not executable logic.
- Helps isolate `userdel` usage/invalid-option behavior from host machine defaults by pinning account-creation defaults in test setup.

### Risks
- Values like `/bin/foobar` and old `EXPIRE` could break tests if a case unexpectedly validates these fields instead of only testing CLI usage errors.
- If harness accidentally uses host `/etc/default/useradd` instead of this fixture, test reproducibility is lost.
- Historical date formats can expose locale/date-parsing assumptions in adjacent setup logic.

### Study notes
- For this test family, verify whether `userdel` tests indirectly call user creation setup; this file likely supports that precondition.
- Cross-check neighboring fixtures to see which fields vary per case; differences usually reveal what behavior each test is trying to isolate.


