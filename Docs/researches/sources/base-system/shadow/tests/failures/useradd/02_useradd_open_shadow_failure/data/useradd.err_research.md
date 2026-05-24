# Research: sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/data/useradd.err

Source group: `group-005469-0ebccc52a087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/data/useradd.err`

### Purpose
Captured expected stderr/output for a negative test where `useradd` fails while opening `/etc/shadow`.

### Important symbols / configuration
- `open FAILURE /etc/shadow 2 ...`
  - Indicates an `open()` failure on `/etc/shadow` with error code `2` (typically `ENOENT`).
- `useradd: cannot open /etc/shadow`
  - User-facing error message that the test likely asserts.

### Dependencies
- Depends on `useradd` behavior from the Shadow suite.
- Depends on filesystem state in test harness (missing/inaccessible `/etc/shadow`).
- Depends on stable stderr formatting (exact strings).

### Integration role
- Acts as a golden error-output fixture for failure test `02_useradd_open_shadow_failure`.
- Validates both low-level failure trace (`open FAILURE ...`) and CLI-level message (`cannot open /etc/shadow`).

### Risks
- Assertion brittleness if error wording changes upstream.
- Locale/i18n differences could break exact string matching.
- Environment-dependent errno/path behavior may vary if test isolation is weak.

### Study notes
- This file is output-only evidence; root cause/setup is defined elsewhere in the test scenario.
- When reviewing related tests, confirm whether matching is exact, regex-based, or line-subset to gauge maintenance cost.

