# Research: sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/data/usermod.err

Source group: `group-008064-e7ccff8f7b12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/13_usermod_usage_bad-f_negativ/data/usermod.err`

- **Purpose**: Golden stderr fixture for a negative `usermod` CLI test case (`bad-f_negativ`). It captures the exact expected error when an invalid numeric value (`-2`) is passed.
- **Important symbols/configuration**:
  - Literal expected output: `usermod: invalid numeric argument '-2'`
  - Implies strict string comparison behavior in the test harness (message text and argument quoting matter).
- **Dependencies**:
  - Depends on `usermod` argument parsing and validation logic producing this exact diagnostic.
  - Depends on test framework logic that reads `data/usermod.err` and compares against runtime stderr.
- **Integration role**:
  - Acts as the assertion oracle for error-path UX and validation correctness in `usermod` option handling.
  - Helps prevent regressions in parser behavior and user-facing diagnostics.
- **Risks**:
  - **Brittleness**: minor message wording/punctuation/localization changes can fail tests even if behavior is still correct.
  - **Locale sensitivity** if tests are not forced to a stable locale.
- **Study notes**:
  - Verify which option in this case expects a numeric argument and why `-2` is invalid in that context.
  - Check whether companion tests cover other invalid numeric forms (non-numeric, overflow, zero/negative boundary cases).

