# Research: sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/data/userdel.err

Source group: `group-005538-9894482cceec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/04_userdel_passwd_rename_failure/data/userdel.err`

- **Purpose**: Expected stderr fixture for a `shadow` test case where `userdel` fails during final replacement of `/etc/passwd` (temp file `/etc/passwd+` cannot be renamed).
- **Important symbols/configuration**:
  - `rename FAILURE /etc/passwd+ /etc/passwd`: low-level filesystem operation failure point.
  - `userdel: failure while writing changes to /etc/passwd`: user-facing error propagated by `userdel`.
- **Dependencies**:
  - Depends on `userdel` writing flow that stages edits in `/etc/passwd+` then atomically renames to `/etc/passwd`.
  - Consumed by test harness assertions matching exact stderr lines.
- **Integration role**:
  - Part of negative-path regression coverage under `tests/failures/userdel/...`.
  - Verifies error reporting when atomic update step fails, not when parsing/auth logic fails.
- **Risks**:
  - String-level fixture is brittle to message wording changes (even if behavior remains correct).
  - Environment-dependent rename failures can be hard to reproduce reliably outside controlled test setup.
- **Study notes**:
  - Confirms `userdel` follows temp-file + rename update strategy for passwd DB.
  - Useful anchor when tracing where rename errno is surfaced and mapped into final CLI diagnostics.

