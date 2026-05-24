# Research: sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/default/useradd

Source group: `group-005492-a2b867b9cd15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/08_useradd_rename_gshadow_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` default configuration in a failure-path test (`08_useradd_rename_gshadow_failure`).
- Provides deterministic non-system defaults so test behavior is isolated from host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify raw default propagation/handling.
- `GROUP=10`: default primary group when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry grace period before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so they should not take effect.

**Dependencies**
- Parsed by `useradd(8)` from Shadow utilities.
- Behavior depends on `useradd` option flow (`-n`, `-g`, defaults vs explicit args).
- Indirectly tied to account/group file operations during the tested failure scenario.

**Integration role**
- Acts as injected config under test-local `config/etc/default/useradd`.
- Supports reproducible failure testing around user/group rename + `gshadow` handling by fixing baseline defaults independent of system config.

**Risks / edge cases**
- Stale date (`EXPIRE=2007-12-02`) can trigger immediate-expired-account behavior in tests if account aging is exercised.
- Invalid shell path may fail login-shell validation in some paths; good for robustness checks but fragile if test expects valid shell.
- Semantics of `GROUP` only apply in specific option combinations; easy to misread during debugging.

**Study notes**
- Comments encode intended semantics; they are important for interpreting expected `useradd` behavior in tests.
- When analyzing failures, separate effects from this defaults file vs effects from rename/`gshadow` failure injection logic.

