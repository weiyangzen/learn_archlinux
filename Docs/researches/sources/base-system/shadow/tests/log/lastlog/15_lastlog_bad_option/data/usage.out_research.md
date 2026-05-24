# Research: sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/data/usage.out

Source group: `group-006564-06c11439e870`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/15_lastlog_bad_option/data/usage.out`

**Purpose**
- Golden/output fixture for a negative CLI test case (`15_lastlog_bad_option`) in `shadow`’s `lastlog` test suite.
- Captures expected stderr/help text when `lastlog` is invoked with an invalid option (`-Z`).

**Important symbols / configuration**
- Error line: `lastlog: invalid option -- 'Z'`
- Usage header: `Usage: lastlog [options]`
- Documented valid options in this snapshot:
  - `-b, --before DAYS`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-t, --time DAYS`
  - `-u, --user LOGIN`
- Formatting (spacing, option order, wording) is part of what tests typically assert.

**Dependencies**
- Indirect dependency on `lastlog` option parser and help/usage emitter behavior.
- Depends on test harness comparison logic (likely exact/near-exact text match against this file).

**Integration role**
- Acts as expected-output baseline for regression detection:
  - Ensures invalid-option handling emits the correct diagnostic.
  - Ensures help text is shown and remains stable for this test scenario.

**Risks**
- Brittle to intentional UX/help-text edits (wording, spacing, ordering, punctuation).
- Locale/i18n differences could break strict text matching if test environment is not fixed to a consistent locale.
- Parser/library changes that alter error phrasing may fail tests even if functionality is otherwise acceptable.

**Study notes**
- This fixture indicates the canonical behavior for unknown short options in this test suite: emit specific invalid-option message, then full usage/options block.
- If updating CLI options, this file likely needs synchronized updates with parser/help output and related tests.

