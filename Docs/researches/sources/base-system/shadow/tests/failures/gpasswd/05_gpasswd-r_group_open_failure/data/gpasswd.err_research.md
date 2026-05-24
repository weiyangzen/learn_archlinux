# Research: sources/base-system/shadow/tests/failures/gpasswd/05_gpasswd-r_group_open_failure/data/gpasswd.err

Source group: `group-005237-d0ce62dc66bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/gpasswd/05_gpasswd-r_group_open_failure/data/gpasswd.err`

- **Purpose**
  - Captures expected stderr output for a negative test where `gpasswd` fails to open `/etc/group`.
  - Serves as a golden error fixture to verify failure-path behavior.

- **Important symbols / configuration**
  - `open FAILURE /etc/group 2 ...`: indicates an injected/open-call failure on `/etc/group`, with error code `2` (`ENOENT`, file not found).
  - `gpasswd: cannot open /etc/group`: user-facing diagnostic expected from `gpasswd`.

- **Dependencies**
  - Depends on test harness behavior that simulates or records `open()` failure conditions.
  - Depends on `gpasswd` emitting stable, exact stderr text (or sufficiently matching logic) for this condition.

- **Integration role**
  - Used by the `05_gpasswd-r_group_open_failure` test case under `shadow` failure tests.
  - Likely compared against actual stderr to assert correct error handling when group database access fails.

- **Risks**
  - Brittle to wording/punctuation/localization changes in `gpasswd` error messages.
  - If errno-to-message formatting changes upstream, fixture may fail despite correct functional behavior.

- **Study notes**
  - This fixture validates a low-level file-open failure path, not business logic around group modifications.
  - When debugging related test failures, check whether failure injection still maps to errno `2` and whether stderr normalization is applied.

