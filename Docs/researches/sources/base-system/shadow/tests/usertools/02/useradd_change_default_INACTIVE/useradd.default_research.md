# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_default_INACTIVE/useradd.default

Source group: `group-007315-dc6634133be6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/02/useradd_change_default_INACTIVE/useradd.default`

### Purpose
Test fixture for `shadow` usertools: provides a controlled `useradd` defaults file where `INACTIVE` is explicitly set to `10` (instead of the common `-1`), likely to verify that `useradd` applies changed default inactivity behavior after password expiry.

### Important symbols / configuration
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: default primary group when `-n` behavior depends on config/flags.
- `HOME=/home`: base home directory path.
- `INACTIVE=10`: key test override; account disables 10 days after password expiration.
- `EXPIRE=`: no default absolute account expiry date.
- `SKEL=/etc/skel`: skeleton files source for home initialization.
- `CREATE_MAIL_SPOOL=no`: disables default mail spool creation.

### Dependencies
- Parsed by `useradd(8)` / shadow user-management tooling.
- Semantics depend on shadow’s config parser and test harness setup (likely temporary config injection).
- Implicitly relies on system paths existing (`/home`, `/etc/skel`, `/bin/sh`) in test environment or mocked context.

### Integration role
- Acts as input data for a specific regression/behavior test (`useradd_change_default_INACTIVE`).
- Verifies default policy loading from config file rather than CLI overrides.
- Helps isolate default-value handling in user creation flow.

### Risks / edge cases
- `GROUP=100` is distro-assumption-sensitive; may not map to `users` everywhere.
- `CREATE_MAIL_SPOOL=no` can affect assertions if tests assume mailbox presence.
- Blank `EXPIRE` requires parser to treat empty as unset, not invalid.
- If test environment does not properly point `useradd` to this file, results may silently use host defaults.

### Study notes
- Compare with baseline fixture where `INACTIVE` is unset/`-1` to confirm behavioral delta.
- Check whether test asserts `/etc/shadow` inactive field (`sp_inact`) value directly or via command output.
- Confirm precedence order: CLI flags vs defaults file vs compiled defaults.

