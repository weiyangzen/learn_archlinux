# Research: sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/default/useradd

Source group: `group-007807-eb4513dda768`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/28_useradd_usage-U_with-g/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` default settings in scenario `28_useradd_usage-U_with-g`.
- Overrides normal system defaults so the test can verify `useradd` behavior deterministically under nonstandard values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: deliberately nonstandard default shell value.
- `GROUP=10`: default primary group ID used in specific option paths (per comments, tied to `-n` behavior).
- `HOME=/tmp`: default home base directory for new accounts.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references, not active.

**Dependencies**
- Consumed by `useradd` default-file parsing logic (`/etc/default/useradd` semantics).
- Behavior also depends on group/account databases available to the test environment (e.g., whether GID `10` exists in fixture data).

**Integration role**
- Part of shadow’s test data tree, not production config.
- Provides controlled defaults while testing interaction of command-line flags (`-U` with `-g`) versus configured defaults.

**Risks / edge cases**
- Nonexistent shell path (`/bin/foobar`) can expose validation-path differences.
- Hardcoded old `EXPIRE` date can force immediate-expiry behavior if test assumes date-independent logic.
- `GROUP=10` may be brittle if fixture NSS/group setup is inconsistent across environments.

**Study notes**
- For this test, compare which fields come from CLI options vs this defaults file.
- Confirm precedence rules: option flags should override defaults where applicable.
- Track whether `-U`/`-g` combination bypasses `GROUP` default or triggers special handling.

