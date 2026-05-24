# Research: sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/default/useradd

Source group: `group-004758-3142f7fe98c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default configuration inside a chroot test case (`03_useradd--root_useradd.default`).
- Provides deterministic `/etc/default/useradd` values so the test can verify how `useradd --root` consumes defaults.

**Important symbols / configuration**
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=10`: fallback primary group only when `-n` is used (per comments); otherwise default behavior is user-private group creation unless overridden by CLI flags.
- `HOME=/tmp`: default base home directory for account creation in this fixture.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting supported knobs but inactive in this fixture.

**Dependencies**
- Consumed by `useradd(8)` behavior in the shadow suite test environment.
- Semantics depend on CLI flag interactions (`-n`, `-g`) and on chrooted filesystem layout.
- Date handling depends on `useradd`’s parser/validation for `EXPIRE`.

**Integration role**
- Acts as an input artifact for chroot-based regression/behavior tests, not production distro policy.
- Enables assertions around precedence of config defaults vs command-line options and default account metadata generation.

**Risks / edge cases**
- Stale `EXPIRE` date (`2007-12-02`) is intentionally old for testing but can cause confusion if reused outside tests.
- `GROUP=10` is distro-specific in comments; numeric GID assumptions may not generalize.
- `HOME=/tmp` is unusual for real systems; safe in tests but risky if copied into operational configs.

**Study notes**
- Treat comments as part of test intent: they encode expected option precedence and behavior.
- When reviewing related tests, track which assertions depend on config defaults versus explicit `useradd` flags.
- Validate whether test expectations are sensitive to locale/date parsing or platform-specific group mappings.

