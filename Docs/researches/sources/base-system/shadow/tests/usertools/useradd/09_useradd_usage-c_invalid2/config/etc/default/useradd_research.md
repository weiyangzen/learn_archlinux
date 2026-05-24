# Research: sources/base-system/shadow/tests/usertools/useradd/09_useradd_usage-c_invalid2/config/etc/default/useradd

Source group: `group-007731-e498a5bfce01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/09_useradd_usage-c_invalid2/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults, scoped to a specific shadow test case (`09_useradd_usage-c_invalid2`).
- Provides deterministic `/etc/default/useradd` values so the test can validate behavior against non-standard defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally non-standard shell path; likely used to exercise validation/error-path behavior.
- `GROUP=10`: default primary group when `-n` is used (per inline comments).
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical/past date).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd` from shadow’s user management tooling.
- Semantics rely on `useradd(8)` option interactions noted in comments (`-n`, `-g` behavior).
- Test behavior may also depend on filesystem presence/validity of paths like `/tmp`, `/bin/foobar`.

**Integration role**
- Acts as environment/config input for this single test scenario under `tests/usertools/useradd/...`.
- Helps isolate command-line usage handling from host system defaults by supplying controlled config.

**Risks / edge cases**
- Invalid shell path (`/bin/foobar`) can trigger failures unrelated to the primary assertion if test setup is not strict.
- Expire date in the past can cause account-expired outcomes that mask other behaviors.
- `GROUP=10` is distro-specific in meaning; comments reference Debian conventions, so portability assumptions are a risk.

**Study notes**
- Inline comments are valuable: they document expected `useradd` precedence rules and intended low-level defaults.
- For debugging this test, check how `useradd` resolves defaults vs CLI flags and which fields are validated eagerly vs lazily.

