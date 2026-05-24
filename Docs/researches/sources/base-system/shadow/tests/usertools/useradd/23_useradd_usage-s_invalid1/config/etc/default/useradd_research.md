# Research: sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/default/useradd

Source group: `group-007787-ccbe7fb32924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults used in Shadow test `23_useradd_usage-s_invalid1`.
- Provides a controlled `/etc/default/useradd` with intentionally nonstandard values to exercise argument/default validation behavior (especially shell handling).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately questionable default login shell path (likely central to this test case).
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so defaults/internal behavior apply.

**Dependencies**
- Consumed by `useradd(8)` test execution via test-local config redirection/mounting.
- Semantics depend on Shadow’s parser for `/etc/default/useradd` keys and date parsing.
- Indirectly depends on system/group database behavior for `GROUP=10`.

**Integration role**
- Acts as deterministic input for one negative/usage-oriented test scenario.
- Isolates `useradd` behavior from host machine defaults so assertions are reproducible.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is in the past, which can trigger immediate-expiry behavior and may confound shell-specific assertions if not isolated by test logic.
- `GROUP=10` is distro-dependent; if test environment does not define expected group semantics, behavior can vary.
- Invalid/nonexistent `SHELL` path may fail at different validation stages depending on build/runtime options.

**Study notes**
- Verify in companion test script whether failure expectation is tied to `-s` CLI argument, default `SHELL`, or both.
- Check whether test harness injects this file as `/etc/default/useradd` and whether any `login.defs` values override related behavior.
- When analyzing failures, separate parsing-time errors (bad config values) from account-creation-time checks (filesystem/userdb state).

