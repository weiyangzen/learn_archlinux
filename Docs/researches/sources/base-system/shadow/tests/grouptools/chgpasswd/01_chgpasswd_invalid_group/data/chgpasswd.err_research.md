# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/01_chgpasswd_invalid_group/data/chgpasswd.err

Source group: `group-005658-84ed3305dc00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/01_chgpasswd_invalid_group/data/chgpasswd.err`

**Purpose**
- Captures the expected stderr output for a `chgpasswd` test case where input references a non-existent group.
- Acts as a golden-output fixture to verify failure handling and rollback behavior.

**Important symbols / configuration**
- Error line: `chgpasswd: line 3: group 'foooo' does not exist`
- Summary line: `chgpasswd: error detected, changes ignored`
- The mention of `line 3` implies the paired test input feeds at least three records and intentionally places the invalid group on the third line.

**Dependencies**
- Depends on `chgpasswd` stderr wording staying stable enough for fixture matching.
- Depends on the surrounding test harness in `shadow/tests/grouptools/chgpasswd/...` to compare runtime stderr against this file.

**Integration role**
- Verifies that `chgpasswd` detects an invalid target group and aborts applying changes (`changes ignored`) rather than partially committing updates.
- Supports regression coverage for transactional/error-path behavior in group password update tooling.

**Risks**
- Brittle against upstream message text changes (punctuation/wording/localization), even if behavior is still correct.
- Hardcoded group name (`foooo`) and line number can fail if test input ordering changes without updating fixture.

**Study notes**
- This fixture is behaviorally significant because it checks both detection (`does not exist`) and safety response (`changes ignored`).
- When reviewing related tests, confirm whether matching is exact or pattern-based; exact matching increases maintenance cost but catches UX regressions in diagnostics.

