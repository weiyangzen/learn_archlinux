# Research: sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/data/pwunconv.err

Source group: `group-005461-a689073a123e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/data/passwd`

**Purpose**
- Fixture `passwd` file for a negative test of `pwunconv` where `/etc/shadow` deletion fails.
- Provides expected account baseline so test behavior isolates unlink-error handling, not parsing failures.

**Important symbols / configuration**
- Standard 7-field `/etc/passwd` entries: `name:passwd:uid:gid:gecos:home:shell`.
- Mixed password markers in field 2:
  - `root:$1$...` (MD5-crypt hash inline in passwd).
  - `*` for many system users (non-login/disabled password auth).
  - `!` for `Debian-exim` and `foo` (locked password).
- Includes system accounts plus user `foo` (`uid/gid 1000`), likely to ensure non-system user coverage.

**Dependencies**
- Consumed by shadow test harness and `pwunconv` logic that reconciles passwd/shadow credential storage.
- Semantics depend on libc/shadow account parsing rules and standard passwd format.

**Integration role**
- Acts as input state for test case `04_pwunconv_unlink_shadow_failure`.
- Likely paired with a shadow fixture (not shown) so test can attempt conversion and then hit forced unlink failure.

**Risks**
- Inline hashed root password and marker semantics may make expectations sensitive to implementation details if parser behavior changes.
- If fixture drift occurs (account ordering/content), string-based golden checks may fail for non-functional reasons.

**Study notes**
- Confirm whether test asserts exact file content post-failure or only stderr/exit status.
- Check if `foo:!` is specifically used to verify locked-user handling during rollback/error paths.

---

### `sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/data/pwunconv.err`

**Purpose**
- Golden stderr output fixture for the failure mode where removing `/etc/shadow` fails.

**Important symbols / configuration**
- Two-line expected diagnostics:
  - `unlink FAILURE /etc/shadow`
  - `pwunconv: cannot delete /etc/shadow`
- Encodes both low-level operation context (`unlink`) and user-facing utility error line.

**Dependencies**
- Depends on test harness comparing process stderr against this file (exact or pattern match).
- Depends on `pwunconv` emitting stable wording for this failure path.

**Integration role**
- Verifies error-reporting contract in `pwunconv` unlink-failure scenario.
- Ensures test catches regressions in failure handling visibility and message propagation.

**Risks**
- Very brittle to wording/punctuation changes, localization, or path formatting differences.
- If stderr includes extra lines in newer versions, strict matching could fail despite correct behavior.

**Study notes**
- Check harness matcher type (exact, substring, regex) to assess maintenance burden.
- Validate whether exit code is also asserted; stderr alone may not fully prove correct failure semantics.

