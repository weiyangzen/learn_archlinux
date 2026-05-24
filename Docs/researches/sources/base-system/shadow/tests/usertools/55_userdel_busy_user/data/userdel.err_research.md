# Research: sources/base-system/shadow/tests/usertools/55_userdel_busy_user/data/userdel.err

Source group: `group-007529-8d70fc667df2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/data/userdel.err`

### Purpose
Golden stderr fixture for the `userdel` busy-user test case. It defines the expected human-facing error message when attempting to delete a user (`foo`) that still has a running process.

### Important Symbols / Configuration
- Literal message template:
  - `userdel: user foo is currently used by process <PID>`
- `<PID>` is a placeholder token in fixture text, indicating test logic likely normalizes or pattern-matches runtime PIDs rather than expecting a fixed numeric value.

### Dependencies
- Consumed by the surrounding shadow test harness under `tests/usertools/55_userdel_busy_user/`.
- Coupled to `userdel` stderr wording from shadow utilities.

### Integration Role
Acts as a regression guard for CLI diagnostics and behavior: confirms `userdel` refuses deletion of an active user and reports the cause in expected format.

### Risks
- Highly brittle to wording/punctuation/localization changes in `userdel` output.
- If test matching is strict and runtime output includes real PID formatting differences, false failures can occur.
- Hardcoded username `foo` implies companion test setup must align exactly.

### Study Notes
- Verify whether harness uses exact compare vs token-aware compare for `<PID>`.
- Check nearby test driver/scripts for locale control (e.g., forcing `C` locale) to avoid i18n-related failures.
- If future message text changes are intentional, this fixture must be updated in lockstep with expected behavior.

