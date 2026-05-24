# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/01_chpasswd-e_open_passwd_failure/data/chpasswd.err

Source group: `group-005204-b6977f5d5b75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/01_chpasswd-e_open_passwd_failure/data/chpasswd.err`

**Purpose**
- Captured stderr fixture for a negative test case where `chpasswd` fails to open `/etc/passwd`.
- Validates that the failure path emits the expected user-facing error text.

**Important symbols / configuration**
- Literal lines under test:
  - `open FAILURE /etc/passwd 2 ...`
  - `chpasswd: cannot open /etc/passwd`
- `2` likely reflects `errno` (`ENOENT`), but this file only preserves output text, not logic.
- File location indicates scope:
  - `failures/chpasswd-PAM` → failure-mode suite for PAM-related `chpasswd` behavior.
  - `01_chpasswd-e_open_passwd_failure` → first scenario in this category.

**Dependencies**
- Consumed by the surrounding test harness (likely diff/compare against actual stderr).
- Depends on stable formatting of `chpasswd` error messages in the tested build/runtime.

**Integration role**
- Acts as a golden output artifact for regression detection.
- Ensures open-passwd failure remains explicit and correctly reported.

**Risks**
- Fragile to minor wording/format changes (localization, errno text style, upstream message edits).
- If tests match exact text, platform/toolchain differences can create false failures.

**Study notes**
- Pair this fixture with the test driver script and expected exit code checks to understand full assertion semantics.
- Confirm whether message matching is exact or regex-based before editing error text in code paths.

