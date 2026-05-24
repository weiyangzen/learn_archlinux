# Research: sources/base-system/shadow/tests/chsh/15_chsh_PAM_error/data/chsh.err

Source group: `group-004827-ff50acaf4eeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/15_chsh_PAM_error/data/chsh.err`

**Purpose**
- Golden stderr fixture for a `chsh` PAM-failure test case.
- Captures the exact user-facing error when PAM returns a critical failure.

**Important symbols / configuration**
- Error text: `chsh: PAM: Critical error - immediate abort`
- Implies test case `15_chsh_PAM_error` is validating PAM error-path behavior, likely via exact string match.

**Dependencies**
- `chsh` binary error formatting.
- PAM integration path in `chsh`.
- Test harness logic that compares actual stderr to this fixture file.

**Integration role**
- Acts as expected output data under test assets (`data/chsh.err`).
- Used to assert that critical PAM errors abort immediately and surface a stable diagnostic message.

**Risks**
- Brittle to wording/punctuation changes in `chsh` or PAM-related message formatting.
- Locale/i18n differences could break strict text comparisons if tests are not locale-pinned.

**Study notes**
- Keep this fixture aligned with the corresponding test driver and locale assumptions.
- If upstream message text changes intentionally, update both fixture and any related assertions/documentation together.

