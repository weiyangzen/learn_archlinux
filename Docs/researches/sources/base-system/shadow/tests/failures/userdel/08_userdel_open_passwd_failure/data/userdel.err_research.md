# Research: sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/data/userdel.err

Source group: `group-005555-1639b5581523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/08_userdel_open_passwd_failure/data/userdel.err`

- **Purpose**: This file appears to be an expected stderr fixture for a negative test case where `userdel` fails to open `/etc/passwd`.
- **Important symbols/configuration**:
  - `open FAILURE /etc/passwd 2 ...`: Likely a test-harness directive that injects or records an `open()` failure on `/etc/passwd` with error code `2` (`ENOENT`).
  - `userdel: cannot open /etc/passwd`: Expected user-facing error message from the `userdel` command.
- **Dependencies**:
  - Shadow test framework/parser that understands the `open FAILURE ...` line format.
  - `userdel` error-path behavior and exact stderr text.
  - System error semantics (`errno=2`) and libc/syscall path for `open`.
- **Integration role**: Validates that when passwd DB access fails, `userdel` emits the correct failure message and exits via the intended error path, protecting regression-sensitive failure handling.
- **Risks**:
  - **String fragility**: Exact message matching can break on wording/punctuation/localization changes.
  - **Errno coupling**: If test assumes `ENOENT` specifically, environment or harness changes could cause false failures.
  - **Format coupling**: If harness directive syntax changes, this fixture may silently become invalid.
- **Study notes**:
  - Confirm whether the first line is consumed by the harness vs. literal expected stderr.
  - Check corresponding test driver for expected exit code and whether stderr matching is strict or regex-based.
  - Verify localization settings in test environment to keep output deterministic.

