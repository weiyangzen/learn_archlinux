# Research: sources/base-system/shadow/tests/grouptools/gpasswd/34_gpasswd_remove_user_from_group/config/etc/default/useradd

Source group: `group-005872-582493c1d688`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/34_gpasswd_remove_user_from_group/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in the `gpasswd` test scenario `34_gpasswd_remove_user_from_group`.  
It provides deterministic `useradd` defaults for the test environment rather than relying on host system defaults.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path to force explicit/default-handling behavior.
- `GROUP=10`: default primary group ID when relevant (`-n` path in comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Parsed by shadow `useradd(8)` defaults logic (`/etc/default/useradd` semantics).
- Indirectly depends on test harness that stages this file under `config/etc/default/useradd`.
- Relevant to `gpasswd` group-tool tests where users/groups may be created as setup.

### Integration Role
- Acts as controlled environment input during test setup for account/group creation.
- Helps ensure `gpasswd` behavior is tested under known account-default conditions.
- Is not application runtime config; it is test-only data under the shadow test tree.

### Risks / Fragility
- `SHELL=/bin/foobar` may fail if setup scripts validate shell existence too strictly.
- `EXPIRE=2007-12-02` is long in the past; can trigger unexpected expiry-related behavior if code paths touch account aging.
- `GROUP=10` assumes predictable group mapping in test namespace; could conflict in poorly isolated environments.
- If tests unintentionally rely on distro defaults, this fixture can mask host-specific regressions.

### Study Notes
- Verify where this fixture is copied into the test root and when `useradd` is invoked in this case.
- Check whether the specific `gpasswd` test path truly needs all fields or only stable parsing coverage.
- Compare with neighboring `gpasswd` test cases for consistency of `/etc/default/useradd` overrides.

