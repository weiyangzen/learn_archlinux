# Research: sources/base-system/shadow/tests/chsh/07_chsh_usage_invalid_user/data/usage.out

Source group: `group-004800-698505e0e283`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/07_chsh_usage_invalid_user/data/usage.out`

**Purpose**
- Golden-output fixture for a `chsh` negative test case where an invalid username is supplied.
- Captures the expected CLI message: `chsh: user 'wronguser' does not exist`.

**Important Symbols / Configuration**
- Literal username token: `wronguser` (test input marker for non-existent account).
- Exact message text is the key assertion surface (string-level match likely).

**Dependencies**
- Depends on `chsh` runtime behavior in the Shadow suite.
- Depends on the test harness logic that reads `data/usage.out` and compares command output.

**Integration Role**
- Acts as expected-output baseline for `tests/chsh/07_chsh_usage_invalid_user`.
- Helps verify user-validation/error-reporting path in command-line usage/error handling.

**Risks**
- Fragile to wording/punctuation changes in upstream `chsh` messages.
- Locale/i18n differences could break strict text comparisons if tests are not locale-pinned.
- Potential mismatch if stderr/stdout routing differs from harness assumptions.

**Study Notes**
- Treat as a contract file, not implementation.
- When investigating failures, check:
  1. Locale/environment settings.
  2. Exact quoting and spacing in emitted error text.
  3. Whether the command output stream changed (stderr vs stdout).

