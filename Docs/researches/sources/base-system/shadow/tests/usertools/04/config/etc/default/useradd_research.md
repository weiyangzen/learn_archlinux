# Research: sources/base-system/shadow/tests/usertools/04/config/etc/default/useradd

Source group: `group-007325-9af5ed93ce71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/04/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults parsing/behavior in Shadow’s `usertools/04` test scenario.
- Provides a controlled `/etc/default/useradd` with explicit, non-production values to validate how defaults are applied.

**Important symbols/configuration**
- `SHELL=/bin/foobar`: deliberately unusual default shell value, useful for asserting config is actually read.
- `GROUP=10`: default group when `-n` is specified (per inline comment); comments also document normal behavior of creating a same-name primary group.
- `HOME=/tmp`: default home base path for new users in this test context.
- `INACTIVE=12`: grace period after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date (fixed historical date for deterministic behavior).
- Commented optional settings:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Consumed by Shadow `useradd` implementation and its defaults-file parser.
- Coupled to the test harness layout under `tests/usertools/04/config/...`, likely injected as config root during test execution.

**Integration role**
- Acts as baseline config input for user-management test cases.
- Encodes expected semantics directly in comments (`-n`, `-g`, primary-group behavior), helping tests target specific branches of `useradd` logic.

**Risks / gotchas**
- Hardcoded historical `EXPIRE` can become semantically tricky if tests compare against runtime “current date” behavior rather than pure parsing.
- `GROUP=10` reflects a distro convention noted in comments, not universally valid outside fixture context.
- Nonexistent shell path (`/bin/foobar`) is intentional for tests but dangerous if reused outside isolated test environments.

**Study notes**
- Cross-check the corresponding `usertools/04` test script/assertions to see which fields are validated as parse-only vs enforced.
- Verify whether test framework uses alternate root/config path; that determines how this fixture overrides host defaults safely.

