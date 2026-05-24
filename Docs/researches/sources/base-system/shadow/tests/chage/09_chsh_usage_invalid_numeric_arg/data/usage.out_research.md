# Research: sources/base-system/shadow/tests/chage/09_chsh_usage_invalid_numeric_arg/data/usage.out

Source group: `group-004574-5cf732b45198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/09_chsh_usage_invalid_numeric_arg/data/usage.out`

### Purpose
Golden output fixture for a `chage` negative-argument test: it captures expected stderr/help text when `chage` receives an invalid numeric value (`'VAL'`), then prints usage and option descriptions.

### Important symbols / configuration
- Error header: `chage: invalid numeric argument 'VAL'`
- Usage line: `Usage: chage [options] LOGIN`
- Option set documented in output:
  - `-d/--lastday`, `-E/--expiredate`, `-I/--inactive`, `-l/--list`, `-m/--mindays`, `-M/--maxdays`, `-R/--root`, `-W/--warndays`, `-h/--help`
- Formatting (line wrapping/indentation) is part of expected behavior for this fixture-based test.

### Dependencies
- Consumed by the test harness for `shadow`’s `chage` tests (exact comparison fixture style).
- Implicit runtime dependencies for matching:
  - Stable CLI help text in the built `chage` binary
  - Locale/message catalog behavior (likely expected in C locale)
  - Consistent wrapping width rules in help output generation

### Integration role
Acts as the reference artifact in a regression test to ensure argument validation and usage/help output remain stable after code changes in `chage` option parsing or messaging.

### Risks
- Brittle to harmless text edits (wording, spacing, wrap width, option order).
- Locale/environment drift can cause false failures if tests are not locale-pinned.
- Path naming (`09_chsh_usage_invalid_numeric_arg` under `chage`) may be confusing and could hinder discoverability/maintenance if intentional naming is unclear.

### Study notes
- If modifying `chage` help or diagnostics, update this fixture alongside parser/message changes.
- Verify whether test compares exact bytes vs normalized lines; exact mode increases maintenance cost.
- Check companion files (test script/expected status) to understand full assertion surface beyond this output blob.

