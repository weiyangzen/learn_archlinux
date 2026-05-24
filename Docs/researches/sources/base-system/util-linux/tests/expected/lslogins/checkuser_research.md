# Research: sources/base-system/util-linux/tests/expected/lslogins/checkuser

Source group: `group-009351-67835938233b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/expected/lslogins/checkuser`

- **Purpose**: Golden expected output for an `lslogins` test case that checks user-last-login reporting in plain table mode.
- **Important symbols / configuration**:
  - Header fields: `USER`, `LAST-LOGIN`, `LAST-TTY`, `LAST-HOSTNAME`.
  - Fixture row uses deterministic values for `root`:
    - ISO-8601 timestamp: `2024-01-29T15:45:15+00:00`
    - TTY: `test-tty`
    - Host: `test-host`
- **Dependencies**:
  - Depends on `lslogins` output formatting contract (column names, spacing, field order).
  - Depends on test fixture data that seeds last-login metadata for `root`.
- **Integration role**:
  - Used by test harness as exact expected text for stdout comparison in non-JSON mode.
  - Acts as regression guard for human-readable formatting and field emission.
- **Risks**:
  - Fragile to harmless formatting changes (column spacing/alignment).
  - Locale/time formatting drift could break match if command behavior changes.
  - Any rename/reorder of headers in upstream `lslogins` will fail this fixture.
- **Study notes**:
  - Treat as snapshot-style contract test.
  - When debugging failures, check whitespace and timestamp normalization first, not only semantic values.

## `sources/base-system/util-linux/tests/expected/lslogins/json_mode`

- **Purpose**: Golden expected output for `lslogins` JSON mode, validating structured serialization of the same login record.
- **Important symbols / configuration**:
  - Top-level object key: `"logins"` (array).
  - Entry keys: `"user"`, `"last-login"`, `"last-tty"`, `"last-hostname"`.
  - Values mirror the plain-mode fixture (`root`, timestamp, tty, host).
- **Dependencies**:
  - Depends on JSON schema/field naming stability from `lslogins`.
  - Depends on deterministic fixture state for last-login data.
- **Integration role**:
  - Test oracle for machine-readable mode; verifies key names, nesting, and values.
  - Complements `checkuser` by checking data-contract stability independent of table formatting.
- **Risks**:
  - Breaks on key renames, additional required fields, or changed nesting.
  - Potential brittleness if test performs strict textual diff instead of semantic JSON compare (ordering/indentation sensitivity).
- **Study notes**:
  - Prefer semantic JSON comparison in harness where possible to reduce noise.
  - This file effectively documents the expected public JSON contract for last-login fields.

