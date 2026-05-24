# Research: sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/data/usermod.err

Source group: `group-007165-616bd1000660`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/47_usermod_-v_invalid_range2/data/usermod.err`

- **Purpose**: Expected `stderr` fixture for a negative test of `usermod -v` subordinate UID range parsing.
- **Important symbols/configuration**: Exact diagnostic string  
  `usermod: invalid subordinate uid range 'a100000-110000'`
- **Dependencies**: Consumed by the Shadow test harness for output matching; implicitly depends on stable CLI error text and typically a fixed locale (often `C`) for deterministic assertions.
- **Integration role**: Verifies input validation rejects non-numeric range bounds (`a100000`), and that the user-facing error is emitted in the expected format.
- **Risks**: Brittle to wording/punctuation/quoting changes in `usermod` diagnostics or localization differences; such changes can fail tests without behavior regressions.
- **Study notes**: This case targets lexical validation of subordinate UID range syntax before semantic range checks. Adjacent tests likely cover other malformed forms and boundary conditions.

