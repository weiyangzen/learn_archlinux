# Research: sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/default/useradd

Source group: `group-007232-f37374b1dea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults in the Shadow test suite (`subids/64_useradd_fill_gap5`).
- Provides deterministic `/etc/default/useradd` values so test behavior does not depend on host distro defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new users (intentionally unusual/nonstandard in tests).
- `GROUP=10`: default group ID used when `-n` is specified.
- `HOME=/tmp`: base default home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options: `SKEL` and `CREATE_MAIL_SPOOL` indicate optional defaults not active in this fixture.

**Dependencies**
- Parsed by Shadow `useradd` logic that reads `/etc/default/useradd`.
- Behavior also depends on system/group database state (e.g., whether GID `10` exists in test environment).
- Interacts with command-line semantics noted in comments (`-n`, `-g`, user-private-group default behavior).

**Integration role**
- Supplies baseline defaults for this specific test case, likely to validate precedence/handling of defaults versus CLI options during user creation and related subid test flow.

**Risks**
- `SHELL=/bin/foobar` may fail in environments that validate shell existence strictly.
- `EXPIRE=2007-12-02` is in the past, which can intentionally force expired-account behavior but may confuse expectations if not explicit in assertions.
- `GROUP=10` is environment-sensitive if test setup does not ensure matching group mapping.

**Study notes**
- Verify how this fixture is mounted/injected for test `64_useradd_fill_gap5`.
- Cross-check test assertions for expected handling of past `EXPIRE` and nonstandard `SHELL`.
- Compare with neighboring test configs to identify which defaults are varied for coverage.

