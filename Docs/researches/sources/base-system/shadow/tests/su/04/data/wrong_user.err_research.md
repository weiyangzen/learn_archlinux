# Research: sources/base-system/shadow/tests/su/04/data/wrong_user.err

Source group: `group-006950-14b9b146cf02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/su/04/data/wrong_user.err`

- **Purpose**
  - Golden/fixture stderr output for an `su` test case involving a nonexistent account (`myuser2`).
  - Encodes the expected failure message: `No passwd entry for user 'myuser2'`.

- **Important symbols / configuration**
  - Literal username token: `'myuser2'`.
  - Exact error string and punctuation are significant for test matching.

- **Dependencies**
  - Consumed by the Shadow test harness under `tests/su/04` (likely compared against runtime stderr).
  - Behavior depends on account resolution via passwd database lookup in the tested `su` binary.

- **Integration role**
  - Validates negative-path UX/error handling when `su` is invoked with an unknown user.
  - Acts as a regression guard for message format/content in this scenario.

- **Risks**
  - Tests can be brittle if upstream wording, quoting style, or localization changes.
  - If environment/user setup accidentally includes `myuser2`, test intent may be undermined.

- **Study notes**
  - Keep this fixture synchronized with test expectations and locale assumptions (typically C locale for stable strings).
  - When refactoring error paths in `su`, update this file only with deliberate compatibility decisions.

