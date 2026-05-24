# Research: sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/data/chage.err

Source group: `group-005174-d1d23b37453b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chage/01_chage_openRW_passwd_failure/data/chage.err`

**Purpose**
- Captured expected stderr/output fixture for a negative `chage` test where opening `/etc/passwd` fails.

**Important symbols / configuration**
- `open FAILURE /etc/passwd 2 ...`
  - Indicates an `open()` failure against `/etc/passwd` with error code `2` (`ENOENT`, file not found).
- `chage: cannot open /etc/passwd`
  - User-facing diagnostic expected from `chage` in this scenario.

**Dependencies**
- Depends on test harness behavior that records syscall-level failure text plus command stderr.
- Tied to libc/kernel errno conventions (`2` meaning `ENOENT`).

**Integration role**
- Acts as a golden output file for the failure-case test `01_chage_openRW_passwd_failure`.
- Validates that `chage` reports open failures predictably when passwd file access is unavailable.

**Risks**
- Fragile if message wording changes upstream (i18n, punctuation, path formatting).
- Errno representation (`2`) assumes stable formatting in the harness output.
- Environment differences could affect exact text if locale is not fixed.

**Study notes**
- This fixture confirms both low-level failure context and high-level CLI error messaging.
- When debugging related test failures, first check:
  1. locale/translation settings,
  2. stderr formatting changes in `chage`,
  3. harness formatting for syscall failure lines.

