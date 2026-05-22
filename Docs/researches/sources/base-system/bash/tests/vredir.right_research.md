# Research: sources/base-system/bash/tests/vredir.right

## Purpose
Golden expected output for `vredir.tests`, including both normal behavior and expected error messages.

## Important symbols/config
- Captures fd values, heredoc content reads, function definitions (`type` output), and error diagnostics.
- Contains expected failures like readonly variable assignment, ambiguous redirect, bad file descriptor, and invalid argument messages.

## Dependencies
- Coupled directly to `vredir.tests` and subtests `vredir1.sub` ... `vredir8.sub`.

## Integration role
Acts as reference oracle for output comparison in Bash test harness (typically diff-based pass/fail).

## Risks
- Highly sensitive to message wording/line numbers/path prefixes.
- Platform-dependent shell error text can cause false failures.

## Study notes
- Read alongside each `vredir*.sub` to map each expected error to its trigger.
