# Research: sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/default/useradd

Source group: `group-007719-241956958c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` test case `06_useradd_usage-b_invalid2`.
- Provides a controlled `/etc/default/useradd` so `useradd(8)` reads deterministic defaults during this scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual/nonstandard shell path; useful for validating behavior when defaults are questionable.
- `GROUP=10`: fixed default primary group when `-n` behavior uses configured group fallback.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: password-expiry grace period in days.
- `EXPIRE=2007-12-02`: fixed absolute expiry date (historical, deterministic test input).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, leaving those behaviors to upstream defaults.

**Dependencies**
- Parsed by `useradd` from Shadow (`/etc/default/useradd` semantics).
- Interacts with other account policy inputs (commonly `login.defs`) and test harness environment that injects this file.

**Integration role**
- Acts as environment configuration for this specific test directory, isolating behavior from host system defaults.
- Supports reproducible CLI/usage-path assertions in `useradd` tests.

**Risks / edge considerations**
- Nonexistent shell (`/bin/foobar`) can make tests sensitive to whether shell existence is validated in the code path under test.
- Very old `EXPIRE` date can trigger date-related logic if test scope accidentally extends beyond usage validation.
- `GROUP=10` is distro-dependent in meaning; safe in isolated tests but ambiguous outside fixture context.

**Study notes**
- Compare with sibling test fixtures to see which keys vary per case and which are baseline.
- For this case, verify whether the test actually exercises `-b` parsing/usage only, or also account-creation paths that might be affected by `SHELL`/`EXPIRE`.
- Keep in mind commented keys indicate intentionally unconfigured behavior, not omissions.

