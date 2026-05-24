# Research: sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/data/gpasswd.err

Source group: `group-005921-6283d6095428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/46_gpasswd_-a_unknown_user/data/gpasswd.err`

**Purpose**
- Golden stderr fixture for a `gpasswd` test case where `gpasswd -a` is called with a nonexistent user.
- Captures the exact expected failure message.

**Important symbols / configuration**
- Expected line:
  - `gpasswd: user 'foooo' does not exist`
- The username token `foooo` is intentionally invalid test data.
- Filename `gpasswd.err` implies stderr comparison in the test harness.

**Dependencies**
- Depends on `gpasswd` producing this exact diagnostic text.
- Depends on the test runner’s output-diff mechanism (likely exact string match, including newline).

**Integration role**
- Serves as assertion data for test `46_gpasswd_-a_unknown_user`.
- Confirms proper validation and user-not-found handling in group administration tooling.

**Risks**
- Fragile to upstream wording changes, punctuation changes, or localization.
- If environment locale is not fixed, message translation could break the test.

**Study notes**
- This fixture validates behavior, not exit code by itself; check companion files in the same test directory for return-code expectations.
- For robust maintenance, ensure tests force a stable locale if they rely on exact English stderr text.

