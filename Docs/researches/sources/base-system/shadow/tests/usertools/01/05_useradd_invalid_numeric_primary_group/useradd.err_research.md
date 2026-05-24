# Research: sources/base-system/shadow/tests/usertools/01/05_useradd_invalid_numeric_primary_group/useradd.err

Source group: `group-007281-a68ab5dd3c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/05_useradd_invalid_numeric_primary_group/useradd.err`

- **Purpose**: Captures the expected `stderr` output for a `useradd` negative test where a numeric primary group (`4242`) is provided but does not exist.
- **Important symbols/configuration**:
  - Exact message: `useradd: group '4242' does not exist`
  - The literal group ID string `'4242'` is part of the assertion surface.
- **Dependencies**:
  - Depends on `useradd` behavior from the Shadow suite.
  - Depends on test harness logic that compares actual stderr against this fixture (likely exact/line-based match).
- **Integration role**:
  - Acts as a golden output file for validating correct error handling in test `05_useradd_invalid_numeric_primary_group`.
  - Ensures invalid numeric primary group input fails with the expected diagnostic.
- **Risks**:
  - **Brittle wording coupling**: minor upstream message text changes (punctuation/quoting/localization) can fail tests without behavioral regressions.
  - **Locale sensitivity** if test environment is not forced to a stable locale.
- **Study notes**:
  - Verify companion test script/inputs to confirm whether `-g 4242` or equivalent is used.
  - Check whether test harness enforces exact match vs regex; exact match implies higher maintenance cost across Shadow versions.

