# Research: sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/default/useradd

Source group: `group-007727-8b4c2bc5a421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` test case `08_useradd_usage-c_invalid1`.  
It provides deterministic `/etc/default/useradd` defaults so the test can validate behavior under non-standard baseline config.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely used to ensure `useradd` reads defaults but does not fail unexpectedly on shell existence in this scenario.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date (old date ensures deterministic “expired” semantics in tests).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by `useradd(8)` from shadow utilities.
- Behavior depends on test harness wiring this file into the test root (likely via chroot/fake root config staging).
- Interacts with account/group defaults and date handling in shadow/libmisc code paths.

### Integration role
- Serves as controlled input config for a specific negative/usage-oriented useradd test.
- Ensures test outcomes are not affected by host system `/etc/default/useradd` values.

### Risks
- Hardcoded `EXPIRE` date is far in the past; if reused outside intended test, accounts may be immediately expired.
- `SHELL=/bin/foobar` can produce invalid login shell assignments if not isolated to test environment.
- `GROUP=10` is distro-dependent semantically; safe only in hermetic test assumptions.

### Study notes
- Compare this fixture with neighboring `useradd` test fixtures to identify which defaults are varied per case.
- Confirm in test code whether `-c` invalid usage path should bypass account creation, making these defaults mostly setup noise vs asserted behavior.
- Trace how the harness mounts `config/etc/default/useradd` into runtime to understand fixture precedence.

