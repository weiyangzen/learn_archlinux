# Research: sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/data/pwck.err

Source group: `group-005003-2681ab2a30d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/24_pwck_locked_shadow/data/pwck.err`

**Purpose**
- Golden stderr fixture for a `pwck` test case where `/etc/shadow.lock` already exists but does not contain a PID.
- Verifies `pwck` reports lock-state details and aborts instead of proceeding.

**Important symbols / configuration**
- Path under test: `/etc/shadow.lock`
- Emitted diagnostics:
  - `existing lock file ... without a PID`
  - `cannot lock /etc/shadow; try again later.`
- Implies test setup creates a malformed/stale lock file state.

**Dependencies**
- Depends on `pwck` lock-handling behavior in the `shadow` toolchain.
- Depends on test harness matching stderr text (likely exact or near-exact comparison).

**Integration role**
- Part of negative-path regression coverage for account database safety.
- Ensures lock acquisition failure is surfaced clearly and operation is blocked.

**Risks**
- Brittle to message wording changes (localization, punctuation, path formatting).
- Environment-specific lock paths or altered diagnostics can cause false failures.
- If harness requires exact match, minor upstream text updates break the test.

**Study notes**
- Confirms `pwck` treats lock files without PID as unusable and refuses to continue.
- Useful when auditing stale lock recovery behavior and user-facing failure messages.

