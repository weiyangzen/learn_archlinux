# Research: sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/data/usage.out

Source group: `group-007748-edeb7ae38244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/13_useradd_usage-e_invalid1/data/usage.out`

**Purpose**
- Captures expected stderr output for a negative `useradd` test case where `-e` receives an invalid date format.

**Important symbols / configuration**
- Literal expected message: `useradd: invalid date '2011-09-09-11'`
- Invalid input under test: `2011-09-09-11` (extra `-11` segment beyond a normal `YYYY-MM-DD` shape).

**Dependencies**
- Produced/validated by the Shadow test harness for `usertools/useradd`.
- Depends on `useradd` date parsing and exact error-string behavior.

**Integration role**
- Golden-output fixture used by test `13_useradd_usage-e_invalid1` to verify input validation and user-facing diagnostics for bad `-e` values.
- Helps prevent regressions in CLI validation behavior and messaging.

**Risks**
- High brittleness if error text changes (wording, quoting, localization), even if behavior stays correct.
- Locale/environment differences could cause false failures if tests are not locale-pinned.

**Study notes**
- File is output-only; no command context is included here.
- To fully validate semantics, pair with the corresponding test driver/input files in the same test directory.

