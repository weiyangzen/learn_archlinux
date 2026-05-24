# Research: sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/data/groupadd.err

Source group: `group-006069-06436708527c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/data/groupadd.err`

- **Purpose**: Captures the expected stderr output for a negative test of `groupadd` when `-K` is passed without a `KEY=VALUE` payload.
- **Important symbols/configuration**:
  - CLI flag: `-K`
  - Validation rule encoded by message: `-K` must be in `KEY=VALUE` form.
  - Expected text: `groupadd: -K requires KEY=VALUE`
- **Dependencies**:
  - Depends on `groupadd` argument parsing/validation behavior from `shadow` grouptools.
  - Consumed by the test harness as a golden stderr file for comparison.
- **Integration role**:
  - Acts as a regression guard for command-line input validation.
  - Ensures invalid `-K` usage fails with a stable, user-facing diagnostic.
- **Risks**:
  - Brittle against wording or punctuation changes in upstream error strings.
  - Locale/i18n differences could break strict text matching if tests are not locale-pinned.
- **Study notes**:
  - This file reflects only one failure mode (`-K` missing `=` assignment), not broader `-K` semantic validation.
  - Review paired test input/driver script for full scenario setup and expected exit code behavior.

