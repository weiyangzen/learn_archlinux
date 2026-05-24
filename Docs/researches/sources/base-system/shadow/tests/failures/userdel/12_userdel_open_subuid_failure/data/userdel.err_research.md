# Research: sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/data/userdel.err

Source group: `group-005571-f3cf22610322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/12_userdel_open_subuid_failure/data/userdel.err`

- **Purpose**: This is an expected stderr fixture for a negative `userdel` test case where opening `/etc/subuid` fails.
- **Important symbols/configuration**:
  - `open FAILURE /etc/subuid 2 ...`: indicates an injected/open-hook failure on `/etc/subuid` with errno `2` (`ENOENT`, “No such file or directory”).
  - `userdel: cannot open /etc/subuid`: expected user-facing error message from `userdel`.
- **Dependencies**:
  - Depends on the test harness mechanism that simulates syscall/file-open failures.
  - Tied to `userdel` behavior in the `shadow` suite and to `/etc/subuid` handling logic.
- **Integration role**:
  - Used as a golden output file for assertion in `tests/failures/userdel/12_userdel_open_subuid_failure`.
  - Verifies that low-level open failure is translated into the correct CLI error text.
- **Risks**:
  - Brittle against wording changes, localization, or formatting changes in `userdel` output.
  - Errno-specific behavior (`2`) may vary if test setup or injection layer changes.
- **Study notes**:
  - Confirm whether the test asserts exact full-text match vs substring/regex.
  - Check nearby fixtures for consistent phrasing patterns (`cannot open ...`) and errno mapping coverage.


