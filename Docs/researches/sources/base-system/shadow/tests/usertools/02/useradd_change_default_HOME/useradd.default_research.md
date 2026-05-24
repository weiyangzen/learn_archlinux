# Research: sources/base-system/shadow/tests/usertools/02/useradd_change_default_HOME/useradd.default

Source group: `group-007314-448c6b094938`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/02/useradd_change_default_HOME/useradd.default`

**Purpose**
- Test fixture for `useradd` defaults in the Shadow test suite (`useradd_change_default_HOME` case).
- Represents an `/etc/default/useradd`-style config used to verify how `useradd` applies default account settings, especially default home behavior.

**Important symbols / configuration**
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: default primary group when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory (key override in this test context).
- `INACTIVE=-1`: disables automatic account disable after password expiry.
- `EXPIRE=`: no default account expiration date.
- `SKEL=/etc/skel`: skeleton files source for home initialization.
- `CREATE_MAIL_SPOOL=no`: do not create mailbox spool at user creation.

**Dependencies**
- Parsed by `useradd(8)` default handling logic (Shadow user management tools).
- Relies on system/test environment expectations:
  - group id `100` meaningfully mapped,
  - `/etc/skel` existing,
  - `/tmp` writable.

**Integration role**
- Inputs behavior for a targeted usertools test scenario.
- Ensures test can observe default-home changes without requiring command-line overrides.
- Likely paired with assertions on created user home path and side effects (e.g., mail spool absence).

**Risks / edge cases**
- `HOME=/tmp` is unusual for real systems; safe only as controlled test data.
- Hardcoded `GROUP=100` can be brittle across distros/environments if mapping differs.
- `CREATE_MAIL_SPOOL=no` may hide regressions related to mailbox creation if other tests assume default `yes`.

**Study notes**
- Compare with upstream/default `useradd.default` to isolate which values are test-driven.
- Check precedence rules in tests: config defaults vs `useradd` CLI flags (`-d`, `-b`, `-g`, `-n`).
- Validate whether this fixture is copied directly into a temp root or merged with other defaults during test setup.

