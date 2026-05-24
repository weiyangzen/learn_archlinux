# Research: sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/default/useradd

Source group: `group-004762-a4cef1da9fa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/04_useradd--root_useradd-D/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` chroot/useradd test case (`04_useradd--root_useradd-D`), representing `/etc/default/useradd` defaults inside a controlled root.
- Provides deterministic non-system defaults so tests can verify `useradd -D`/default-handling behavior without relying on host config.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally uncommon shell value, useful to prove config is being read from test root.
- `GROUP=10`: default group ID used when `-n` logic applies (per comments).
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: inactivity days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options document optional knobs (`SKEL`, `CREATE_MAIL_SPOOL`) but keep them inactive for this scenario.

**Dependencies**
- Consumed by `useradd(8)` from the `shadow` suite when pointed at this test root/chroot.
- Semantics depend on `useradd` option interactions (`-D`, `-n`, `-g`) and parser support for this file format.

**Integration role**
- Acts as configuration input in a repo test harness under `tests/chroot/.../config/etc/default/`.
- Supports regression testing of default resolution under `--root` mode, isolating behavior from real `/etc/default/useradd`.

**Risks / edge cases**
- Hardcoded date (`2007-12-02`) is in the past; if a test creates users with defaults, account-expiry behavior may dominate outcomes.
- `SHELL=/bin/foobar` may be nonexistent; tests must avoid assuming shell validity checks are bypassed.
- `GROUP=10` is distro-dependent in meaning; tests should assert numeric/default plumbing, not human group naming assumptions.

**Study notes**
- This file is primarily a **behavior trigger fixture**, not production policy.
- For analysis of failures, check whether test expectations involve:  
  1. `useradd -D` output formatting,  
  2. default inheritance during account creation,  
  3. option precedence versus file defaults.

