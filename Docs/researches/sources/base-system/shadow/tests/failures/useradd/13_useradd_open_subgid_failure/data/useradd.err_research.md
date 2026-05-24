# Research: sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/data/useradd.err

Source group: `group-005514-12cf03e84b02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/data/useradd.err`

### Purpose
Captures the expected stderr/output for a failure-path test where `useradd` cannot open `/etc/subgid` (OS error `2`, “No such file or directory”).

### Important Symbols / Configuration
- `open FAILURE /etc/subgid 2 ...`
  - Indicates an instrumented/open-wrapper trace line: attempted `open()` failed with errno `2`.
- `useradd: cannot open /etc/subgid`
  - User-facing error message that the test likely asserts verbatim.

### Dependencies
- Depends on `useradd` behavior in shadow’s failure handling for subordinate GID file access.
- Depends on test harness matching exact output text/lines.
- Implicit dependency on errno semantics (`2` = missing file).

### Integration Role
This file is a golden output fixture for `tests/failures/useradd/13_useradd_open_subgid_failure`, validating that:
1. the low-level open failure is observed, and  
2. `useradd` reports a clear, stable error message.

### Risks
- Brittle to output wording/format changes (localization, punctuation, trace format).
- Brittle across platforms if errno trace formatting differs.
- If `/etc/subgid` handling changes (optional vs required), this fixture may become stale.

### Study Notes
- This test encodes both diagnostic trace and CLI message, suggesting dual-layer assertions (internal failure + external UX).
- Useful anchor when refactoring `useradd` subid handling: preserve or intentionally update both lines and adjust fixture accordingly.

