# Research: sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/config/etc/default/useradd

Source group: `group-005333-daaf71be0d7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/grpck/03_grpck_system_gshadow_open_failure/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a Shadow test scenario (`grpck` failure case).  
It defines default `useradd(8)` account-creation parameters inside the test config root.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell (intentionally nonstandard/path-likely-invalid).
- `GROUP=10`: default primary group when `-n` behavior relies on this setting.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account lock delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date).
- Commented options:
  - `SKEL` (skeleton files source dir)
  - `CREATE_MAIL_SPOOL` (mailbox creation toggle)

### Dependencies
- Consumed by `useradd` from the Shadow toolchain.
- Effective only if the test harness points tools at this fixture `config/etc/default/useradd` (not host `/etc/default/useradd`).

### Integration role
- Provides deterministic account defaults during test setup for this failure suite.
- Although the case name is about `grpck`/`gshadow` open failure, this file helps shape the surrounding account/group environment used by test scripts.

### Risks / caveats
- `SHELL=/bin/foobar` can break login-shell validity checks if a test unexpectedly requires executable shell paths.
- `EXPIRE=2007-12-02` may force immediate-expired accounts in real-time contexts.
- `GROUP=10` is distro/layout-specific; assumptions may fail outside controlled fixtures.
- `HOME=/tmp` is unsafe for real systems; acceptable only in isolated test environments.

### Study notes
- Treat this as data, not logic: behavior impact comes from how test setup invokes `useradd`.
- For deeper traceability, inspect neighboring setup scripts in the same test directory to confirm which fields are actually exercised.

