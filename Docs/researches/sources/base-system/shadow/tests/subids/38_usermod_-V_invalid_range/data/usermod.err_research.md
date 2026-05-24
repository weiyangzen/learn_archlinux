# Research: sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/data/usermod.err

Source group: `group-007129-21f2db642437`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/data/usermod.err`

### Purpose
Defines the expected stderr output for a shadow `usermod` subids test case where `-V` is given an invalid subordinate UID range format.

### Important Symbols / Configuration
- Literal expected message: `usermod: invalid subordinate uid range '110000'`
- Implies `110000` is treated as malformed for the `-V` parser (likely missing required range structure, e.g. start/count or start-end format depending on implementation).

### Dependencies
- Consumed by the test harness for `tests/subids/38_usermod_-V_invalid_range`.
- Coupled to exact `usermod` error text emitted by the shadow version under test.

### Integration Role
- Acts as a golden stderr fixture.
- Verifies CLI validation behavior and user-facing diagnostics for invalid subordinate UID range input.

### Risks
- Brittle against upstream wording/punctuation changes in error messages.
- Locale/i18n differences could break exact string matching if tests are not forced to C locale.
- If parser semantics change (accepted formats expanded), this fixture may become stale.

### Study Notes
- Confirm how `-V` expects subordinate UID ranges in this shadow tree (parser + manpage).
- Check whether tests compare full stderr line or substring; strict full-line matching increases maintenance cost.
- Verify test environment locale handling to avoid false negatives.

