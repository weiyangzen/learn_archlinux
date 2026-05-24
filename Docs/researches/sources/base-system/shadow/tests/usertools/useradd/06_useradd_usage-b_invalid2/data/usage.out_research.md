# Research: sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/data/usage.out

Source group: `group-007720-8e6b986f0119`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/data/usage.out`

### Purpose
Captures the expected stderr/output for a `useradd` negative test case where the `-b` (base directory) argument is invalid.

### Important symbols/configuration
- Message content:
  - `useradd: invalid base directory '/home/no`
  - `body'`
- The embedded newline inside the quoted path (`/home/no\nbody`) is the key condition being validated.

### Dependencies
- Depends on `useradd` argument validation behavior in the Shadow `usertools` test suite.
- Coupled to locale/message text format (likely assumes English output and exact phrasing).

### Integration role
- Acts as a golden output fixture used by the test harness to confirm correct rejection and error messaging for malformed base directory input.
- Ensures `useradd` does not accept newline-containing or otherwise broken path input.

### Risks
- Brittle against message wording changes, localization, or punctuation differences.
- Could fail if output formatting changes (e.g., escaping newline differently) even when behavior remains correct.

### Study notes
- Verify companion test inputs to confirm how newline is injected into `-b`.
- Check whether harness performs exact match vs regex/normalized comparison.
- If maintaining portability, consider whether tests should pin semantic error class rather than full literal text.

