# Research: sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/data/usage.out

Source group: `group-007784-d3cd13994ec9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/22_useradd_usage-p_invalid2/data/usage.out`

**Purpose**
- Golden-output fixture for a `useradd` test case that validates handling of an invalid `-p` field value.

**Important symbols / configuration**
- Captured stderr text:
  - `useradd: invalid field 'no`
  - `body'`
- The split across two lines indicates the rejected field contains an embedded newline (`no\nbody`).

**Dependencies**
- Consumed by the shadow test harness for `usertools/useradd` (comparison against actual command output).
- Depends on exact message formatting from the `useradd` implementation under test.

**Integration role**
- Acts as a strict expected-output artifact for test `22_useradd_usage-p_invalid2`.
- Verifies that malformed password-field input is detected and reported as an invalid field.

**Risks**
- Brittle against wording/punctuation/localization changes in `useradd` diagnostics.
- Newline-sensitive fixture: line-ending normalization or escaping behavior changes could cause false failures.

**Study notes**
- This fixture confirms parser-level validation behavior, not account-creation side effects.
- The embedded newline case is specifically important for input sanitization and error-path coverage.

