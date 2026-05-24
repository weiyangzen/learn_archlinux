# Research: sources/base-system/shadow/tests/log/lastlog/13_lastlog-u_range_invalid2/data/lastlog.err

Source group: `group-006558-9c1a0f2772e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/13_lastlog-u_range_invalid2/data/lastlog.err`

**Purpose**
- Golden stderr fixture for a `lastlog` negative test case.
- Captures expected error output when `-u` receives an invalid user/range token (`foo-`).

**Important Symbols / Configuration**
- Literal expected message:
  - `lastlog: Unknown user or range: foo-`
- Implies test scenario is validating argument parsing/validation for user-range syntax.

**Dependencies**
- Consumed by the shadow test harness for `lastlog` CLI tests.
- Behavior depends on `lastlog` error formatting and lookup/parsing logic for `-u` values.

**Integration Role**
- Acts as assertion data: test passes only if runtime stderr matches this expected text (or matching rule in harness).
- Helps guard regressions in input validation and user-facing diagnostics for malformed range arguments.

**Risks**
- Brittle against wording/punctuation changes in error messages.
- Potential locale/i18n sensitivity if tests are not forced to a fixed locale.
- If username/range parser behavior changes, fixture may need coordinated updates.

**Study Notes**
- Pair with the corresponding test command/input file in `13_lastlog-u_range_invalid2` to confirm exact invocation.
- Check harness matching mode (exact vs substring) to understand strictness of this fixture.

