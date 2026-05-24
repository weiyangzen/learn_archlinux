# Research: sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/data/userdel.err

Source group: `group-005575-7948fee28b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/data/userdel.err`

- **Purpose**
  - Captures expected stderr/output for a negative test where `userdel` fails to open `/etc/subgid`.
  - Validates error-path behavior and user-facing messaging in the Shadow `userdel` test suite.

- **Important Symbols / Configuration**
  - `open FAILURE /etc/subgid 2 ...`: indicates an injected/mock `open()` failure on `/etc/subgid` with errno `2` (typically `ENOENT`).
  - `userdel: cannot open /etc/subgid`: expected `userdel` error message to compare against test output.

- **Dependencies**
  - Depends on test harness mechanisms that can force syscall/file-open failures (or simulate missing files).
  - Depends on `userdel` reading `/etc/subgid` during account deletion logic.

- **Integration Role**
  - Acts as a golden output file for failure-case regression tests.
  - Ensures CLI diagnostics remain stable when subordinate GID data cannot be accessed.

- **Risks / Fragility**
  - Error text is string-sensitive; upstream wording or localization changes can break tests.
  - Errno-to-message assumptions may vary across environments if not fully controlled by harness.
  - If `userdel` behavior changes to tolerate missing `/etc/subgid`, this fixture may become outdated.

- **Study Notes**
  - Confirm where `open FAILURE ...` lines are generated (harness vs program stderr) to understand assertion boundaries.
  - Cross-check sibling `userdel` failure fixtures for consistent formatting and errno handling conventions.

