# Research: sources/arch-packaging/aurweb/test/test_email.py

## Purpose
Tests email test harness integration and `aurweb.testing.email.Email` inspection utilities.

## Important Symbols / Config
- Local `sendmail()` helper executes configured sendmail binary and writes RFC822-like content.
- `test_email_glue` checks stable decoding path through `Email.glue()`.
- `test_email_dump` / `test_email_dump_multiple` validate formatted dump output and indexing.

## Dependencies
- Subprocess execution (`Popen`, `PIPE`).
- `aurweb.config` notifications `sendmail` path.
- `Email` helper test filesystem setup via `email_test` fixture.

## Integration Role
Validates test-only mail capture infrastructure used by other suites asserting outbound notifications.

## Risks
- Relies on configured fake sendmail script behavior from test setup.

## Study Notes
- Focuses on observability helpers rather than SMTP transport correctness.
