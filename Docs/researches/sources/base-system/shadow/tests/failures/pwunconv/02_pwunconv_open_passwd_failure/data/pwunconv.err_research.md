# Research: sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/data/pwunconv.err

Source group: `group-005455-bba1f28971b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/data/pwunconv.err`

### Purpose
Captures the expected stderr output for a negative test where `pwunconv` cannot open `/etc/passwd` (simulated `open` failure with errno `2`).

### Important symbols / configuration
- `open FAILURE /etc/passwd 2 ...`
  - Indicates forced `open()` failure on `/etc/passwd`.
  - `2` corresponds to `ENOENT` (No such file or directory).
- `pwunconv: cannot open /etc/passwd`
  - User-facing diagnostic expected from `pwunconv`.

### Dependencies
- Depends on `pwunconv` error-message behavior and wording.
- Depends on test harness support for syscall/file-open fault injection (`open FAILURE ...` line format).
- Implicit dependency on libc/POSIX errno semantics (`ENOENT`).

### Integration role
- Acts as a golden error output fixture for `shadow` test suite failure scenario `02_pwunconv_open_passwd_failure`.
- Verifies graceful failure path and stable diagnostic when primary account database is unavailable.

### Risks
- Brittle to message text changes (punctuation/wording/path formatting).
- Locale/i18n changes could break exact-match assertions if tests are not locale-pinned.
- Platform differences in injected failure formatting may affect the first line.

### Study notes
- This fixture validates both low-level failure injection visibility and high-level CLI error reporting.
- Useful anchor when auditing regressions in `pwunconv` file-opening logic or error handling paths.


