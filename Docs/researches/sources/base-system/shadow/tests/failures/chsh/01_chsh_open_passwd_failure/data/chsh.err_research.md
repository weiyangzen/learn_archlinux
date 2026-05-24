# Research: sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/data/chsh.err

Source group: `group-005219-68218813f09c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/data/chsh.err`

- **Purpose**
  - Golden stderr fixture for a negative `chsh` test case where opening `/etc/passwd` fails.
  - Confirms both a low-level failure trace line and the user-facing `chsh` error message.

- **Important symbols / configuration**
  - `open FAILURE /etc/passwd 2 ...`
    - Indicates an `open()` failure on `/etc/passwd` with error code `2` (commonly `ENOENT`).
  - `chsh: cannot open /etc/passwd`
    - Expected CLI-visible error text from `chsh`.

- **Dependencies**
  - Depends on test harness logic that compares actual stderr output against this fixture.
  - Depends on deterministic wording/format from `chsh` and any syscall-failure instrumentation used by the test setup.

- **Integration role**
  - Part of `tests/failures/chsh/...` suite validating robust error handling when account database access is unavailable.
  - Acts as regression guard for diagnostics and failure-path behavior.

- **Risks**
  - Brittle to message wording, localization, or formatting changes (extra spaces, punctuation, translated strings).
  - Error code/output format differences across libc/platform/test wrappers could cause false failures.

- **Study notes**
  - Treat this as an exact-output contract, not functional logic.
  - When changing `chsh` error reporting, update this fixture and related failure tests together.
  - If portability issues appear, consider pattern-based matching for stable substrings instead of full-line strict match.

