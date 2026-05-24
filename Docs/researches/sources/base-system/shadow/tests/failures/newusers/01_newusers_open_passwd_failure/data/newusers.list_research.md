# Research: sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/data/newusers.list

Source group: `group-005374-02917c3a507b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/data/newusers.err`

**Purpose**
- Golden stderr fixture for a negative test: `newusers` fails when `/etc/passwd` cannot be opened.

**Important symbols / configuration**
- `open FAILURE /etc/passwd 2 ...`: indicates a simulated/open syscall failure on `/etc/passwd` with errno `2` (`ENOENT`).
- `newusers: cannot open /etc/passwd`: expected user-facing error text.

**Dependencies**
- Consumed by the test harness for `shadow`’s `newusers` failure tests.
- Depends on stable stderr formatting from `newusers` and deterministic failure injection setup.

**Integration role**
- Acts as expected output for regression checking in `01_newusers_open_passwd_failure`.
- Validates both low-level failure trace visibility and high-level CLI error messaging.

**Risks**
- Brittle against wording/format changes in `newusers` or localization.
- Errno/rendering differences across environments could break strict text matching.

**Study notes**
- Confirm whether harness does exact match vs pattern match.
- Check if tests force locale (`LC_ALL=C`) to avoid message drift.

---

## FILE: `sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/data/newusers.list`

**Purpose**
- Input account record for invoking `newusers` in this failure-path test.

**Important symbols / configuration**
- Single colon-separated entry:
  - login: `foo`
  - password field: `fooPass`
  - additional fields include group/name/home/shell slots, ending with `/bin/sh`.
- Field placement is crafted to be syntactically valid enough that the test targets file-open failure, not parsing failure.

**Dependencies**
- Parsed by `newusers` according to its input format rules.
- Used together with failure injection that prevents opening `/etc/passwd`.

**Integration role**
- Provides minimal realistic payload so the test exercises startup/account-processing path until passwd open fails.

**Risks**
- If parser expectations change, this line may fail earlier for format reasons, masking intended failure condition.
- Plaintext password fixture may trigger policy/tooling alarms in broader scans (even though test-only).

**Study notes**
- Verify format compatibility with current `newusers` manpage/parser behavior.
- Ensure this fixture remains minimal and focused on the intended `/etc/passwd` open failure path.

