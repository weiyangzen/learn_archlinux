# Research: sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config/etc/default/useradd

Source group: `group-004751-c471e382f052`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in a chroot test case.
- Provides deterministic `/etc/default/useradd` values so the test can verify how `useradd` resolves defaults (shell, group, home, aging/expiry) under `--root`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new users (intentionally nonstandard-looking).
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default parent home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented options:
  - `SKEL` (skeleton files source).
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Consumed by `useradd` behavior in shadow’s test harness.
- Interacts with account defaults logic and, indirectly, other policy files (for example `login.defs`) in the same chroot test scenario.

**Integration role**
- Acts as controlled input for `tests/chroot/useradd/02_useradd--root_login.defs/...`.
- Helps validate precedence/interaction between `/etc/default/useradd` and other account policy configuration during user creation.

**Risks / edge observations**
- `SHELL=/bin/foobar` may fail in real systems if shell existence/validity checks are strict; likely intentional for test isolation.
- `EXPIRE=2007-12-02` is in the past, which can force immediately expired accounts; useful for testing but unsafe if reused outside tests.
- `GROUP=10` is distro-dependent; comments acknowledge Debian mapping (`users`), so portability assumptions are explicit.

**Study notes**
- This file is configuration-only (no executable logic); behavior must be understood in `useradd` option-precedence code and test assertions.
- Key learning target: when `useradd` uses these defaults vs. CLI flags (`-n`, `-g`, explicit shell/home/expiry options).

