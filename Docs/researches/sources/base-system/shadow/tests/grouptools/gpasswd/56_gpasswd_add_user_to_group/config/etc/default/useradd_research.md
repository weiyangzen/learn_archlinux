# Research: sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/default/useradd

Source group: `group-005960-803ab10c3b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/56_gpasswd_add_user_to_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` test scenario (`56_gpasswd_add_user_to_group`) that provides a synthetic `/etc/default/useradd`. It is designed to force predictable `useradd(8)` defaults during test execution rather than relying on host system defaults.

### Important Symbols / Configuration
- `SHELL=/bin/foobar`
  - Intentionally nonstandard shell path to verify the config is being read/applied.
- `GROUP=10`
  - Default primary group ID when `useradd -n` is used.
- `HOME=/tmp`
  - Default home directory base for new users.
- `INACTIVE=12`
  - Days after password expiry before permanent account disable.
- `EXPIRE=2007-12-02`
  - Default account expiration date.
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`
  - Present as documented defaults but intentionally inactive in this fixture.

### Dependencies
- Consumed by `useradd` behavior in Shadow tooling/tests.
- Indirectly affects `gpasswd` test setup because user/group creation state must be deterministic before group membership operations are validated.
- Assumes parser compatibility with key-value format used by Shadow’s default config reader.

### Integration Role
This file is part of test-local config under `tests/grouptools/gpasswd/.../config/etc/default/`, likely overlaid into a sandbox/chroot test root. It stabilizes account creation semantics so the `gpasswd add user to group` flow is tested against controlled baseline values.

### Risks
- `EXPIRE=2007-12-02` is historically expired; if the test path unintentionally enforces account expiry checks, user operations could fail for reasons unrelated to group management.
- `SHELL=/bin/foobar` may break login/shell-dependent checks if any test step assumes executable shell existence.
- `GROUP=10` may collide with environment-specific expectations if fixture isolation is incomplete.
- Fixture can become misleading if Shadow’s `/etc/default/useradd` semantics evolve and test comments/config drift from parser behavior.

### Study Notes
- Verify in corresponding test scripts whether `useradd -n` is actually used; that determines whether `GROUP=10` is operative.
- Check whether account expiry is asserted/ignored in this test case to evaluate whether `EXPIRE` is a deliberate edge condition vs legacy artifact.
- Cross-read Shadow’s `useradd` config parsing path to confirm which keys are honored in test mode and which are ignored.

