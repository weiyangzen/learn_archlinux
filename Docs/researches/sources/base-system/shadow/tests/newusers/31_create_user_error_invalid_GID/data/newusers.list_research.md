# Research: sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/data/newusers.list

Source group: `group-006713-492227bcc595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/data/newusers.err`

- **Purpose**: Expected stderr fixture for a negative `newusers` test case where group creation fails due to an invalid GID token.
- **Important symbols/configuration**:
  - `invalid group ID '1foo'`: confirms parser rejects non-numeric GID input.
  - `line 1: can't create group`: ties failure to first record in input list.
  - `error detected, changes ignored`: asserts transactional/rollback behavior on error.
- **Dependencies**: Consumed by the test harness comparing actual `newusers` stderr output against this exact text (and likely order).
- **Integration role**: Defines pass criteria for `31_create_user_error_invalid_GID`; validates both validation logic and failure messaging.
- **Risks**:
  - Message text is brittle across locales/version wording changes.
  - Minor punctuation/quote differences can cause false negatives in strict output matching.
- **Study notes**:
  - Useful for understanding expected UX/error semantics of `newusers`.
  - Indicates test expects a hard stop with no partial state application.

### FILE: `sources/base-system/shadow/tests/newusers/31_create_user_error_invalid_GID/data/newusers.list`

- **Purpose**: Input fixture fed to `newusers` to trigger invalid-GID handling.
- **Important symbols/configuration**:
  - Record: `foo:fooPass::1foo:User Foo - Gecos Field::/bin/sh`
  - Field of interest: `1foo` in the GID position (non-numeric), intentionally malformed.
  - Other fields provide otherwise plausible user data so failure is isolated to GID parsing.
- **Dependencies**: Parsed by `newusers` according to its colon-separated input format; paired with `newusers.err` in this test.
- **Integration role**: Drives the exact failure path validated by this test directory.
- **Risks**:
  - Reliance on implicit field positions; misunderstanding format could misread which field is invalid.
  - If parser behavior changes (e.g., permissive coercion), test expectation may need update.
- **Study notes**:
  - Good minimal repro input for invalid GID validation.
  - The fixture is intentionally single-line to make line-numbered error assertions deterministic.

