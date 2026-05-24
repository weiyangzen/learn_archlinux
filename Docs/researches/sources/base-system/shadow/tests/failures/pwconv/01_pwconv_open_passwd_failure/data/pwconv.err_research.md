# Research: sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/data/pwconv.err

Source group: `group-005437-465587d61a9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwconv/01_pwconv_open_passwd_failure/data/pwconv.err`

### Purpose
Captures the expected stderr output for a negative test where `pwconv` fails to open `/etc/passwd` (errno `2`, “No such file or directory”). This fixture validates error-path behavior, not success behavior.

### Important Symbols / Configuration
- `open FAILURE /etc/passwd 2 ...`
  - Indicates a forced or observed `open()` failure on `/etc/passwd` with error code `2`.
- `pwconv: cannot open /etc/passwd`
  - Canonical user-facing error message expected from `pwconv`.
- Implied test scenario directory:
  - `tests/failures/pwconv/01_pwconv_open_passwd_failure/` suggests this is case 01 in a failure suite.

### Dependencies
- Depends on `pwconv` emitting stable stderr text.
- Depends on test harness logic that compares actual stderr against this fixture.
- Depends on environment/setup that triggers missing/inaccessible `/etc/passwd` condition (or a syscall-mocking layer that simulates it).

### Integration Role
Acts as a golden-output artifact for regression testing in the Shadow suite’s `pwconv` failure cases. It ensures the tool:
- Detects inability to open passwd database.
- Reports a clear, expected message.

### Risks
- Fragile against message wording changes (localization, punctuation, capitalization).
- Errno-specific behavior (`2`) may vary if test setup changes from “missing file” to other open failures (permission, EIO, etc.).
- If stderr includes extra diagnostics in newer versions, strict matching may fail.

### Study Notes
- Confirm whether harness does exact match or substring/regex match; exact matching increases brittleness.
- Check companion test inputs/setup in this directory to see how `open` failure is induced.
- Compare with other `pwconv` failure fixtures to infer expected error-message conventions across the suite.

