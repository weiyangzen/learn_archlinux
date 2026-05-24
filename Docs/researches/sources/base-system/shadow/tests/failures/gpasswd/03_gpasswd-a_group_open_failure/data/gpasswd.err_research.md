# Research: sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/data/gpasswd.err

Source group: `group-005231-5cfb4fb63c91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/03_gpasswd-a_group_open_failure/data/gpasswd.err`

- **Purpose**
  - Captures the expected stderr/output for a negative test where `gpasswd` fails to open `/etc/group`.
  - Validates user-facing error behavior for the `gpasswd -a` failure path.

- **Important symbols / configuration**
  - `open FAILURE /etc/group 2 ...` indicates a forced/open failure condition; `2` is consistent with `ENOENT` (missing file).
  - `gpasswd: cannot open /etc/group` is the exact error string under test, so wording is contract-like for this test fixture.

- **Dependencies**
  - Depends on test harness logic that compares actual stderr/output to this fixture.
  - Indirectly tied to libc `open()` errno handling and `gpasswd` error-reporting code paths.

- **Integration role**
  - Part of `shadow` failure tests for `gpasswd`; this fixture is a golden output file ensuring regressions in error handling/messages are caught.

- **Risks**
  - Brittle to message text changes (even harmless wording/punctuation updates can fail tests).
  - Locale/i18n differences could break matching if test environment is not fixed to expected language/output.
  - If errno mapping or path handling changes, fixture may become stale.

- **Study notes**
  - When investigating failures here, check:
    1. Whether `/etc/group` open failure is still intentionally simulated.
    2. Whether errno `2` expectation is still valid for the simulated scenario.
    3. Whether test matching is exact-string vs pattern-based (affects maintainability).

