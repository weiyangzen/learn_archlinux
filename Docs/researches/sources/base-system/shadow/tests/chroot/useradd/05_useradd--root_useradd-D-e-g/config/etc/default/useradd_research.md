# Research: sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/default/useradd

Source group: `group-004768-41465ad16e36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config/etc/default/useradd`

### Purpose
Test fixture for `shadow`’s `useradd` chroot test case (`05_useradd--root_useradd-D-e-g`).  
It defines deterministic defaults in `etc/default/useradd` so the test can verify how `useradd` reads and applies default account settings.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for newly created users in this test context.
- `GROUP=10`: default primary group ID used when `-n` behavior is involved (per comments); influences group assignment logic.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password inactivity disable period (days).
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by `useradd(8)` from the shadow suite.
- Depends on test chroot layout having compatible paths/IDs (`/bin/foobar`, GID `10`, `/tmp`) if behavior is validated against filesystem/group DB state.
- Semantics rely on shadow’s `useradd` option/default resolution rules (`-D`, `-e`, `-g`, etc. inferred from test path naming).

### Integration role
- Serves as controlled input for a specific regression/behavior test under `tests/chroot/useradd`.
- Likely paired with expected outputs/assertions to confirm defaults are loaded from chroot-local config, not host config.

### Risks
- `SHELL=/bin/foobar` may be intentionally nonstandard; if test unexpectedly requires shell existence, it can fail for environment reasons rather than logic.
- Hardcoded `EXPIRE=2007-12-02` is in the past, which may trigger immediate-expiry behavior depending on assertion intent.
- `GROUP=10` assumes stable meaning of GID 10 in test data; mismatch in fixture passwd/group files can cause noisy failures.

### Study notes
- Confirm whether this case validates `useradd -D` display/update behavior vs actual user creation behavior.
- Cross-check sibling files in this test case (expected stdout/stderr, passwd/group fixtures) to map which defaults are asserted.
- Pay attention to precedence: CLI flags vs `etc/default/useradd` values vs compiled defaults.

