# Research: sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/data/lastlog.err

Source group: `group-006555-d157501e31b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/12_lastlog-u_range_invalid1/data/lastlog.err`

**Purpose**
- Captures the expected stderr output for a negative test case where `lastlog` is invoked with an invalid `-u` user/range argument.

**Important symbols / configuration**
- Literal expected message:
  - `lastlog: Unknown user or range: foo-bar`
- `foo-bar` is the invalid token under test (treated as neither a resolvable user nor a valid range expression).

**Dependencies**
- Depends on `lastlog` program behavior and its exact error-string format.
- Indirectly tied to name/range parsing logic in `lastlog` and test harness output matching rules.

**Integration role**
- Serves as a golden stderr fixture in `12_lastlog-u_range_invalid1`, used to verify correct failure-path diagnostics.
- Helps ensure CLI validation behavior remains stable during regressions/refactors.

**Risks**
- Brittle against wording/punctuation/localization changes in `lastlog` error messages.
- If tests do strict string matching, minor upstream message edits can fail tests without functional breakage.

**Study notes**
- This file is diagnostic-output-only; no executable logic.
- When debugging failures, compare actual stderr normalization (newline/locale/prefix) against this exact expected line.

