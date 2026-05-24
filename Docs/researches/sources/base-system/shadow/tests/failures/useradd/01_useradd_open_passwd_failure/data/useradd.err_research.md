# Research: sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/data/useradd.err

Source group: `group-005465-a4ce170310a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/data/useradd.err`

### Purpose
Expected stderr fixture for a negative `useradd` test case where opening `/etc/passwd` fails (`errno 2`, “No such file or directory”).

### Important Symbols / Configuration
- Literal failure trace line:
  - `open FAILURE /etc/passwd 2 ...`
- Expected user-facing error:
  - `useradd: cannot open /etc/passwd`
- File path and directory naming imply this belongs to test case `01_useradd_open_passwd_failure`.

### Dependencies
- Consumed by the test harness for `shadow` `useradd` failure tests.
- Depends on deterministic stderr matching behavior (exact or near-exact line comparison, depending on harness rules not shown here).

### Integration Role
- Acts as a golden-output file validating that:
  1. low-level open failure is surfaced in diagnostics, and
  2. `useradd` emits a clear high-level error for `/etc/passwd` access failure.

### Risks
- Brittle against wording/format changes in `useradd` diagnostics.
- Locale/i18n differences could break strict text matching if harness is not locale-pinned.
- If errno rendering or trace verbosity changes, this fixture may fail despite correct behavior.

### Study Notes
- Check adjacent test driver files to confirm whether matching is exact, regex-based, or normalized.
- Verify whether `open FAILURE ...` is produced by a wrapper/mock layer vs. `useradd` itself.
- Confirm locale is fixed (commonly `C`) for stable stderr assertions.

