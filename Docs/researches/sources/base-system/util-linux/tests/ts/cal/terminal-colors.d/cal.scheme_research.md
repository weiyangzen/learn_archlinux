# Research: sources/base-system/util-linux/tests/ts/cal/terminal-colors.d/cal.scheme

Source group: `group-009402-9019a63d7af9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/cal/terminal-colors.d/cal.scheme`

### Purpose
Defines a color scheme fixture used by `util-linux` `cal` terminal-color tests. It maps semantic calendar tokens (workday, weekend, today, etc.) to color values expected by the test suite.

### Important Symbols / Configuration
- `workday yellow`
- `weekend red`
- `today \e[48;5;160m\e[38;5;221`
- `header magenta`
- `weeks green`
- `weeknumber blue`

Observations:
- Most entries use named colors.
- `today` uses raw ANSI escape fragments instead of a named color.

### Dependencies
- Consumed by `cal` color-handling test logic in `util-linux/tests/ts/cal`.
- Depends on terminal/ANSI color parsing behavior in the `cal` implementation under test.
- Likely interpreted alongside other `terminal-colors.d` fixtures and parser rules.

### Integration Role
Acts as test input to verify:
- semantic token-to-color mapping,
- precedence/handling of named colors vs raw escape sequences,
- rendering behavior for specific calendar regions (`today`, headers, week numbers).

### Risks / Edge Cases
- `today` value appears potentially incomplete: `\e[38;5;221` has no trailing `m` in this snippet.
- If intentional, it may test malformed escape handling; if accidental, it can cause parser failure or unstable expectations.
- Mixed format (names + raw escapes) can expose parser inconsistencies across environments.

### Study Notes
- Confirm whether the missing `m` in `today` is deliberate by comparing sibling scheme fixtures.
- Trace which parser path accepts named color tokens vs raw escapes.
- Check expected-output files to see whether malformed sequences are sanitized, rejected, or passed through.

