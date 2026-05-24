# Research: sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/data/usermod.err

Source group: `group-007477-e440960c2d63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/data/usermod.err`

### Purpose
Expected stderr fixture for a `shadow` usertools test case where `usermod -g` is given an invalid/nonexistent group name.

### Important Symbols / Configuration
- Literal expected message:
  - `usermod: group 'fooinvalid' does not exist`
- Encodes both:
  - Program prefix: `usermod:`
  - Validation target: group name `fooinvalid`

### Dependencies
- Consumed by the surrounding test harness in `tests/usertools/42_usermod_-g_invalid_group_name`.
- Depends on exact stderr matching behavior (string content and likely newline).

### Integration Role
- Acts as the golden output for negative-path validation.
- Verifies that `usermod` rejects unknown primary group names and reports a clear error.

### Risks
- Brittle to wording/localization changes in `usermod` diagnostics.
- May fail if stderr formatting changes (prefix, quoting, punctuation, newline).

### Study Notes
- This file alone indicates expected behavior, not exit code; exit status is likely asserted elsewhere in the same test case.
- The fixture confirms test intent: invalid group-name handling for `-g` rather than numeric GID parsing behavior.

