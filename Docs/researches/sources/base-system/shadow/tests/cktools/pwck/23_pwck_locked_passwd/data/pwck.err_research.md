# Research: sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/data/pwck.err

Source group: `group-005000-a11687d7bcfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/23_pwck_locked_passwd/data/pwck.err`

### Purpose
Expected stderr fixture for a `pwck` test case where `/etc/passwd` is already “locked” by an invalid lock file state.

### Important Symbols / Configuration
- `pwck`: account database consistency checker from `shadow` tooling.
- `/etc/passwd.lock`: lock sentinel file used to serialize passwd edits.
- Error text indicates two conditions:
  1. Lock file exists but has no PID metadata.
  2. `pwck` refuses to proceed and reports lock acquisition failure.

### Dependencies
- `pwck` lock-handling behavior and exact error message formatting.
- Test harness likely performs string/line comparison against this file.
- Environment must simulate lock-file presence without PID content.

### Integration Role
- Serves as canonical expected output for test `23_pwck_locked_passwd`.
- Validates defensive behavior: tool should not modify/check in a potentially unsafe concurrent state.

### Risks
- Brittle to upstream wording changes, punctuation, or path differences.
- Locale/i18n differences could break strict text matching.
- If lock-file implementation changes (e.g., PID handling), fixture may become stale.

### Study Notes
- This fixture implies `pwck` treats malformed lock files conservatively (fail-closed).
- Useful for understanding passwd database locking semantics and failure diagnostics in `shadow` test coverage.

