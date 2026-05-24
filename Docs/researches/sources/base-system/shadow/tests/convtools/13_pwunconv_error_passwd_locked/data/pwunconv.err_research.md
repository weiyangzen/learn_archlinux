# Research: sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/data/pwunconv.err

Source group: `group-005066-d1420d2dc367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/13_pwunconv_error_passwd_locked/data/pwunconv.err`

**Purpose**
- Golden stderr fixture for a `pwunconv` failure case where `/etc/passwd.lock` exists but is malformed/stale (no PID), so locking `/etc/passwd` fails.

**Important symbols / configuration**
- Literal expected messages:
  - `pwunconv: existing lock file /etc/passwd.lock without a PID`
  - `pwunconv: cannot lock /etc/passwd; try again later.`
- Key paths: `/etc/passwd.lock`, `/etc/passwd`.
- Implied scenario tag from directory name: `13_pwunconv_error_passwd_locked`.

**Dependencies**
- Consumed by the shadow test harness as expected stderr output.
- Tied to `pwunconv` lockfile handling behavior and exact message text.

**Integration role**
- Verifies error-path UX and lock-safety behavior in conversion tools tests.
- Guards against regressions in diagnostics and locking failure handling.

**Risks**
- Brittle to upstream wording/punctuation/localization changes (string-exact match likely).
- Environment-specific path expectations could break if tools or tests become configurable.

**Study notes**
- This fixture confirms two-step failure semantics: detect invalid existing lock, then abort with retry guidance.
- Useful anchor when tracing lockfile parsing and lock acquisition logic in `pwunconv`.

