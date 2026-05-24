# Research: sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/default/useradd

Source group: `group-006988-8362d2d602cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in a Shadow test case (`03_useradd_no_subgid`), providing deterministic baseline values from `/etc/default/useradd` during test execution.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value; useful for verifying config ingestion rather than relying on host defaults.
- `GROUP=10`: default primary group when `-n` behavior applies per comment.
- `HOME=/tmp`: default base home directory for new accounts.
- `INACTIVE=12`: grace period (days) after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiration date (clearly old, likely intentional test data).
- Commented knobs retained for reference: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by Shadow `useradd(8)` behavior in the test environment.
- Semantics depend on command-line options (`-n`, `-g`) as noted in comments.
- Interacts with surrounding test harness config under `tests/subids/.../config`.

**Integration Role**
- Serves as input data for a specific subids test scenario (`no_subgid`), helping isolate behavior from system-global `/etc/default/useradd`.
- Ensures reproducible behavior across environments by pinning defaults explicitly.

**Risks / Edge Cases**
- Hard-coded legacy date (`EXPIRE=2007-12-02`) can force immediate-expired-account behavior if actually applied.
- Nonexistent shell path (`/bin/foobar`) may trigger validation or login failures depending on code path.
- `GROUP=10` may not map to expected group in all environments outside the fixture context.
- `HOME=/tmp` is permissive and atypical; could mask home-directory policy issues.

**Study Notes**
- This file is primarily a **behavioral test fixture**, not production guidance.
- Comments encode expected `useradd` option precedence; useful when tracing why defaults are or are not applied.
- When reading test results, distinguish failures caused by subid logic from deliberate odd defaults in this fixture.

