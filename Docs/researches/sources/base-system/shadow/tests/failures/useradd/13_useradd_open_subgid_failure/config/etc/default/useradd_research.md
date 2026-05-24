# Research: sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/default/useradd

Source group: `group-005513-1b2645d5b33b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` default settings in a failure-case test (`open_subgid_failure`). It provides deterministic `/etc/default/useradd` values so test behavior is reproducible.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify `useradd` behavior when defaults are odd or invalid.
- `GROUP=10`: default primary group used with `-n` mode.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry inactivity window.
- `EXPIRE=2007-12-02`: default account expiration date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults come from tool behavior or other config.

### Dependencies
- Parsed by `useradd(8)` from Shadow utilities.
- Interacts indirectly with group/account backend files (`/etc/passwd`, `/etc/group`, `/etc/subgid`) during account creation flows.
- May be combined with other policy files (for example `login.defs`) depending on code path.

### Integration Role
In this specific failure suite, this file is part of the isolated config tree under `tests/failures/.../config/etc/default/`, helping ensure the tested failure is tied to subgid-open handling rather than host system defaults.

### Risks / Edge Cases
- Invalid shell path and expired default date can cause additional warnings/failures if test expectations are not tightly scoped.
- `GROUP=10` assumes group id semantics that may vary across environments unless fully sandboxed by the test harness.
- Commented options mean implicit defaults may differ across Shadow versions.

### Study Notes
- For this case, confirm whether `open_subgid_failure` is expected before or after default parsing; that determines whether these values are merely setup noise or actively part of assertions.
- Check sibling fixtures in the same test directory to see which fields are intentionally varied versus boilerplate.

