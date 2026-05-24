# Research: sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/data/userdel.err

Source group: `group-005534-7852db4f4867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/data/passwd`

**Purpose**
- Fixture `/etc/passwd` content for a `userdel` failure-path test (`shadow rename failure` case).
- Establishes baseline account database state before the forced write/rename failure on `/etc/shadow`.

**Important symbols / configuration**
- Standard passwd schema: `name:passwd:uid:gid:gecos:home:shell`.
- All entries use `x` in password field, implying password hashes are expected in `/etc/shadow`.
- Includes mostly system accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) and one named service user `Debian-exim` (`uid/gid 102`).

**Dependencies**
- Depends on companion shadow-related fixtures (not shown here) and test harness logic that runs `userdel`.
- Semantic dependency on shadow-utils behavior: passwd and shadow files must remain consistent through user deletion flow.

**Integration role**
- Input data for `tests/failures/userdel/03_userdel_shadow_rename_failure`.
- Lets the test isolate shadow-write failure handling without needing a minimal synthetic passwd format.

**Risks**
- If the deletion target user in the test script changes and is absent/present mismatch occurs, test meaning shifts.
- Broad system-like fixture can hide which account is actually under test unless paired script clearly names it.

**Study notes**
- Cross-check the test driver and shadow fixture to identify the exact username being deleted.
- Confirm whether this passwd file is expected to remain unchanged after failure (rollback expectation).

---

### FILE: `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/data/userdel.err`

**Purpose**
- Golden stderr/output fixture for expected failure messages when shadow file replacement fails.

**Important symbols / configuration**
- Expected lines:
  - `rename FAILURE /etc/shadow+ /etc/shadow`
  - `userdel: failure while writing changes to /etc/shadow`
- First line appears to be fault-injection instrumentation output; second is the user-facing `userdel` error.

**Dependencies**
- Tied to deterministic error injection at rename step (`/etc/shadow+` -> `/etc/shadow`).
- Depends on message text stability (and likely English locale) in `userdel` and harness tooling.

**Integration role**
- Assertion target for this failure test: verifies that rename failure is surfaced and reported as write failure.

**Risks**
- Brittle against localization, wording changes, or path formatting differences.
- If instrumentation prefix (`rename FAILURE ...`) changes, test may fail despite correct `userdel` behavior.

**Study notes**
- Check whether matcher is exact-text or regex; exact matching raises maintenance cost.
- Verify whether stdout/stderr stream separation matters in the harness for these two lines.

