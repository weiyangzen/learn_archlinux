# Research: sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/default/useradd

Source group: `group-007895-bb9af67db903`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config/etc/default/useradd`

**Purpose**
- Test-specific `useradd` defaults file used by Shadow’s `useradd` test suite (`50_useradd-r`), likely to force deterministic behavior when validating `useradd` option handling (especially interaction with defaults).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: overrides default login shell to a nonstandard value to make shell-selection behavior observable in tests.
- `GROUP=10`: sets numeric default group when `-n` path is exercised (per inline comment).
- `HOME=/tmp`: sets base home directory prefix for created users.
- `INACTIVE=12`: default inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by Shadow `useradd(8)` logic (and test harness invoking `useradd`).
- Semantics depend on how `useradd` merges CLI flags (`-n`, `-g`, `-D`, etc.) with `/etc/default/useradd`.

**Integration role**
- Serves as fixture config under test data tree (`tests/.../config/etc/default/useradd`), not production system config.
- Provides controlled defaults so test assertions can verify precedence and side effects of `useradd` options.

**Risks / edge cases**
- `EXPIRE` is a historical fixed date (`2007-12-02`), so account expiry may be immediately in the past in modern test runs; tests must expect that explicitly.
- `SHELL=/bin/foobar` may not exist; if tests accidentally validate shell existence instead of config propagation, behavior can differ by environment.
- Numeric `GROUP=10` is distro/environment-dependent if group mappings leak from host instead of isolated test setup.

**Study notes**
- Focus review on precedence rules between this file and CLI flags (`-n`, `-g`, explicit shell/home/expire options).
- Confirm whether test harness chroots/mocks NSS/group DB; otherwise `GROUP=10` portability may be fragile.
- Check if `useradd -D` output in this test is expected to reflect these fixture values verbatim.

