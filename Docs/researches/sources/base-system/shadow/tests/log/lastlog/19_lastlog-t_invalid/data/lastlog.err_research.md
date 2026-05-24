# Research: sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/data/lastlog.err

Source group: `group-006576-c73009b5892a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/19_lastlog-t_invalid/data/lastlog.err`

- **Purpose**: Golden stderr fixture for a `lastlog` negative test case. It records the expected CLI error message when an invalid numeric argument (`-2`) is passed.
- **Important symbols/configuration**:
  - Exact expected output string: `lastlog: invalid numeric argument '-2'`
  - File location implies test case `19_lastlog-t_invalid`, likely validating argument parsing/validation behavior.
- **Dependencies**:
  - Consumed by the test harness in `shadow/tests/log/lastlog/...` that compares actual stderr vs this fixture.
  - Depends on stable error text format from the `lastlog` binary/parser.
- **Integration role**:
  - Acts as a regression guard for input validation UX and correctness.
  - Helps ensure invalid numeric arguments are rejected with a deterministic, user-facing diagnostic.
- **Risks**:
  - **Brittleness**: Any wording/punctuation/i18n change in `lastlog` error messages can break tests without functional regression.
  - Locale/environment differences could affect output if tests are not locale-pinned.
- **Study notes**:
  - Treat this as a strict textual contract, not behavior logic.
  - When debugging failures, check whether behavior changed or only message text changed.

