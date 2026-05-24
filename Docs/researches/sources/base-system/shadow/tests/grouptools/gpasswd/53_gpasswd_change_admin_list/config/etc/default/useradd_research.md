# Research: sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/config/etc/default/useradd

Source group: `group-005948-1b4b34b88930`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/53_gpasswd_change_admin_list/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` test scenario (`gpasswd` admin-list change case). It defines non-default account-creation settings to control and validate behavior of `useradd(8)` in a reproducible environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell; useful for verifying that configured defaults are read/applied.
- `GROUP=10`: default primary group when `useradd -n` is used (instead of creating a user-private group).
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date, likely for deterministic test behavior).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd` from `shadow` suite via `/etc/default/useradd`.
- Indirectly relevant to tests that create/modify users/groups, including `gpasswd`-related workflows, because account defaults affect created test principals.

### Integration role
Provides a deterministic account-default baseline under test config path (`config/etc/default/useradd`), likely mounted/copied into isolated test root so test commands run against controlled defaults rather than host system defaults.

### Risks / gotchas
- `SHELL=/bin/foobar` may break login-shell assumptions if any test expects executable shell.
- `EXPIRE=2007-12-02` can cause immediately expired accounts on modern dates; safe only if test expects/handles it.
- `HOME=/tmp` may create collisions or permission side effects across parallel tests.
- `GROUP=10` assumes group id semantics in test environment; fragile if fixture group DB differs.

### Study notes
- Verify which test steps invoke `useradd` and with which flags (`-n`, `-g`, `-D`) to understand which defaults are actually exercised.
- Cross-check companion fixture files (`/etc/passwd`, `/etc/group`, PAM/login defs) to confirm consistency with `GROUP=10` and expiry behavior.
- Treat this as test-scoped config, not production guidance.

