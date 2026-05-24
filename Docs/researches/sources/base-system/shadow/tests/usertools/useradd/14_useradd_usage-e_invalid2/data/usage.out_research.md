# Research: sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/data/usage.out

Source group: `group-007752-d63be42144d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/data/usage.out`

**Purpose**
- Golden-output fixture for a negative `useradd` test case (`-e` invalid date input), asserting the CLI emits an error for `1900-09-11`.

**Important symbols / configuration**
- Exact expected line:
  - `useradd: invalid date '1900-09-11'`
- Implies strict validation of date input and exact stderr text matching in the test harness.

**Dependencies**
- Depends on `useradd` error-message behavior and date-validation logic.
- Depends on test framework comparing output text exactly (including punctuation/quoting).

**Integration role**
- Acts as expected-output data used by the `14_useradd_usage-e_invalid2` test to verify rejection path and user-facing diagnostics.

**Risks**
- Brittle against wording changes, localization/i18n, or formatting changes in `useradd` messages.
- If validation rules change (e.g., accepted date range), this fixture may fail and require update.

**Study notes**
- Filename/path strongly indicates this is for `-e` (expire date) invalid-input handling.
- No additional context here on why `1900-09-11` is invalid; that rationale must be confirmed in adjacent test script/source.

