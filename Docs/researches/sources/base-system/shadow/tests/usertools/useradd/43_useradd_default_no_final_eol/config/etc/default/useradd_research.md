# Research: sources/base-system/shadow/tests/usertools/useradd/43_useradd_default_no_final_eol/config/etc/default/useradd

Source group: `group-007867-003abaa5e745`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/43_useradd_default_no_final_eol/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default configuration parsing, likely focused on handling a config file variant in test case `43_useradd_default_no_final_eol`.
- Encodes explicit defaults that `useradd(8)` should consume when creating accounts.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally nonstandard, useful for asserting config application).
- `GROUP=10`: default group ID when `-n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=42`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `CREATE_MAIL_SPOOL=`: defined but empty; tests behavior of blank-valued key.
- `SKEL` is commented out; tests fallback behavior when unset.

**Dependencies**
- Consumed by Shadow `useradd` tooling (`useradd(8)` behavior and its config parser).
- Semantics depend on system account/group policy expectations (GID meaning, shell validity, date handling).

**Integration role**
- Lives under Shadow test data path and is meant to be injected as `/etc/default/useradd` during test execution.
- Supports coverage of default-value ingestion and edge handling (notably empty assignment and likely missing final newline per test name).

**Risks / edge cases**
- Values are unsafe for real systems (`/bin/foobar`, expired date in 2007, `/tmp` as home base) and should remain test-only.
- Empty `CREATE_MAIL_SPOOL` may expose parser differences between “unset”, “empty”, and boolean defaults.
- Date parsing (`EXPIRE`) can be locale/format sensitive if parser behavior changes.

**Study notes**
- Compare expected test assertions with each key to see which defaults are actually honored by `useradd`.
- Confirm whether this fixture intentionally omits final EOL at file end (core scenario implied by directory name).
- Track precedence rules: CLI flags vs `/etc/default/useradd` vs compile-time defaults.

