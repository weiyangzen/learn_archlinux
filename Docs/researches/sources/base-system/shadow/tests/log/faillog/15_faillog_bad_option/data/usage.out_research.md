# Research: sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/data/usage.out

Source group: `group-006354-f94ec89974f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/15_faillog_bad_option/data/usage.out`

**Purpose**
- Golden output fixture for a negative CLI test: `faillog` invoked with an invalid option (`-Z`).
- Captures both the error line and the canonical help/usage text expected by the test.

**Important symbols / configuration captured**
- Error signature: `faillog: invalid option -- 'Z'`
- Usage header: `Usage: faillog [options]`
- Option matrix documented in output:
  - `-a/--all`, `-h/--help`, `-l/--lock-secs`, `-m/--maximum`, `-r/--reset`,
  - `-R/--root`, `-t/--time`, `-u/--user LOGIN/RANGE`
- Multi-line wrapped description for `-u` is part of expected formatting.

**Dependencies**
- Depends on `faillog` CLI help text behavior and option parser behavior (likely `getopt`-style invalid-option reporting).
- Depends on stable wording/spacing/newlines in help output for exact-match test harnesses.

**Integration role**
- Used by test case `15_faillog_bad_option` as expected stdout/stderr artifact.
- Validates regression-sensitive UX contract: invalid argument handling plus discoverable usage guidance.

**Risks**
- Brittle to harmless upstream text changes (punctuation, spacing, wrapping, option description edits).
- Locale/i18n differences could break comparisons if test environment is not forced to a fixed locale.
- Parser implementation changes may alter invalid-option formatting (`'Z'` quoting style, prefix text).

**Study notes**
- This fixture encodes CLI interface expectations, not business logic.
- When updating `faillog` options/help text, this file likely must be updated in lockstep with test expectations.
- Good candidate to compare with neighboring `faillog` test fixtures to map the full error-handling matrix.

