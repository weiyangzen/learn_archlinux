# Research: sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/default/useradd

Source group: `group-007891-691fd29062cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/config/etc/default/useradd`

### Purpose
Test fixture for `useradd` defaults used in the `49_useradd-G_invalid_group` scenario. It overrides baseline account-creation defaults so the test can verify behavior under nonstandard configuration values.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell path.
- `GROUP=10`: default primary group when `-n` is used; affects fallback group behavior.
- `HOME=/tmp`: default parent home directory.
- `INACTIVE=12`: inactivity lock window after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry date (historical/past).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving default behavior from code/runtime.

### Dependencies
- Consumed by `shadow`’s `useradd(8)` logic during test execution.
- Depends on parser/semantics of `/etc/default/useradd` key-value format.
- Effective behavior may also depend on system group database (`/etc/group`) and test harness setup.

### Integration role
- Acts as injected config under test-local `config/etc/default/useradd`, not production system config.
- Supports a negative-path test (`-G invalid group`) by combining explicit defaults with command-line options to ensure correct precedence/error handling.

### Risks
- Date-based fields (`EXPIRE`) are permanently in the past, which can unintentionally trigger expiry-related failures if test assertions are broad.
- `SHELL=/bin/foobar` may fail validation on systems/builds that enforce shell existence.
- `GROUP=10` assumes stable meaning of GID 10; portability risk across distros/environments.

### Study notes
- Verify precedence: CLI flags vs `/etc/default/useradd` values (`-g`, `-n`, `-G` interactions).
- Check whether `GROUP` is ignored when a user-private group is auto-created (default path without `-n`/`-g`).
- Confirm test intent isolates invalid supplementary group handling rather than failing earlier on shell/expiry defaults.

