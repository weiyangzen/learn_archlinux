# Research: sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/default/useradd

Source group: `group-007408-7bae121642b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow `usertools` tests, providing a custom `/etc/default/useradd` configuration.
- Forces deterministic defaults when account-management commands read `useradd` defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell override (intentionally unusual for test visibility).
- `GROUP=10`: default primary group when `-n` behavior is involved (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- Optional knobs shown but disabled: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by Shadow tools that consult `/etc/default/useradd` (primarily `useradd`; may indirectly affect related user-management test flows).
- Semantics depend on system/group database expectations (e.g., GID `10` meaning differs by distro/layout).

**Integration role in this test area**
- Lives under `tests/usertools/25_usermod-G_locked_group/...`, so it likely shapes baseline account attributes before/while `usermod` behavior is exercised.
- Provides controlled defaults so test assertions can focus on locked-group behavior rather than host defaults.

**Risks / gotchas**
- `EXPIRE` is a hardcoded past date; if applied broadly, accounts could be immediately expired.
- `SHELL=/bin/foobar` may be invalid on real systems; safe for fixture use, risky outside test harness.
- `GROUP=10` is environment-sensitive if group mappings differ.
- Comments describe behavior nuances (`-n`, `-g`), so misreading these can cause incorrect test assumptions.

**Study notes**
- Treat this as test data, not production guidance.
- When reviewing related tests, verify exactly which command path reads this file and under what flags (`-n`, `-g`) to interpret outcomes correctly.

