# Research: sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/default/useradd

Source group: `group-007803-a8ec19938397`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/27_useradd_usage-k_without-m/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default configuration (`/etc/default/useradd`) used by the `shadow` test case `27_useradd_usage-k_without-m`.
- Provides deterministic defaults so the test can validate `useradd` behavior when specific flags (notably `-k` and lack of `-m`) interact with global defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new accounts in this test context.
- `GROUP=10`: default group used when `-n` is specified (per comments); otherwise primary group behavior depends on flags.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior not enabled here.

**Dependencies**
- Consumed by `useradd(8)` from `shadow` user-management tooling.
- Semantics depend on `useradd` option parsing and precedence between CLI flags and `/etc/default/useradd`.

**Integration role**
- Acts as controlled input for the test harness under `tests/usertools/useradd/...`.
- Likely combined with test-internal passwd/group/home environment to assert exact account-creation outcomes.

**Risks / fragility**
- `SHELL=/bin/foobar` may intentionally be nonstandard; if validation rules tighten, test expectations may break.
- Hardcoded `GROUP=10` assumes stable group mapping in test environment.
- `EXPIRE=2007-12-02` is long past; if tests compare against current-date logic, behavior can be sensitive to implementation changes.
- Comments mention behavior around `-n`/`-g`; any upstream semantic changes in those flags could invalidate assertions.

**Study notes**
- Verify precedence rules: CLI (`-s`, `-g`, `-d`, `-e`, `-f`, `-k`, `-m`) vs defaults file.
- For this specific case, focus on what `-k` does when `-m` is omitted and how `SKEL` handling is expected.
- Cross-check whether this fixture is used verbatim or transformed by the test harness before invocation.

