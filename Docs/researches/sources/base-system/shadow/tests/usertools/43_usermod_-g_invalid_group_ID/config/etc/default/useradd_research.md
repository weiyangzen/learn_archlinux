# Research: sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/default/useradd

Source group: `group-007480-7e923aa44af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow tools (`useradd`/possibly `usermod` workflows) that simulates `/etc/default/useradd` with explicit non-default values.
- Lets the test run in a controlled config environment rather than host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config reading vs shell existence assumptions.
- `GROUP=10`: default primary group when `-n` behavior applies (as comments note).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity lockout window after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date (static, historical).
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Parsed by Shadow account-management utilities using `/etc/default/useradd` semantics.
- Date parsing behavior for `EXPIRE` and integer parsing for `GROUP`/`INACTIVE`.
- Test harness must mount/use this fixture path as effective config.

**Integration role**
- Belongs to test case `43_usermod_-g_invalid_group_ID`; likely part of an isolated fake `/etc` tree used during negative-path validation.
- Ensures deterministic defaults so the test target (`-g` invalid group ID behavior) is not influenced by machine-local policy.

**Risks / edge cases**
- `EXPIRE=2007-12-02` can force immediately expired accounts if actually applied, potentially masking the intended `-g` failure signal.
- `SHELL=/bin/foobar` may trigger extra validation failures in stricter builds.
- `GROUP=10` assumes a specific group namespace; could differ across environments if isolation is incomplete.

**Study notes**
- Separate “active” keys from commented documentation lines when tracing behavior.
- For debugging this test, confirm which defaults are consumed by `usermod` vs only by `useradd`.
- Check failure ordering: invalid `-g` should be validated before side effects from default shell/expiry where possible.

