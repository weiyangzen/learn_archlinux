# Research: sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005956-d05db736463a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/default/useradd`

### Purpose
Test-fixture version of `/etc/default/useradd` used inside a `gpasswd` test scenario (`no_gshadow_file`). It defines deterministic account-creation defaults so test behavior is reproducible and isolated from host system settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell default.
- `GROUP=10`: fixed default primary group when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/static).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

### Dependencies
- Parsed by `useradd(8)` from shadow utilities.
- Semantics depend on shadow’s config parser and account-creation flow.
- Indirect dependency on test harness that installs this file under test root (`config/etc/default/useradd`).

### Integration role
- Acts as environment control data for the test case.
- Even though the test target is `gpasswd`, this file helps ensure no implicit host defaults leak into related account/group operations performed during setup or assertions.

### Risks / edge cases
- `EXPIRE` hardcoded to 2007 may trigger immediate-expiry behavior if used in runtime account creation; acceptable for fixture use but risky if reused elsewhere.
- Nonexistent shell (`/bin/foobar`) can break login-oriented checks if fixture escapes test scope.
- Numeric group `10` is distro-dependent; safe only in isolated test roots.

### Study notes
- Distinguish fixture config from production defaults: values are likely chosen for detectability, not realism.
- Verify whether this specific `gpasswd` test actually invokes `useradd`; if not, this may still be shared baseline config in the test scaffold.
- When tracing failures, check which tools read `/etc/default/useradd` in the test path vs host path.

