# Research: sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/data/usermod.err

Source group: `group-007133-80dd6ddc662b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/data/usermod.err`

- **Purpose**
  - Golden stderr fixture for a Shadow test case validating `usermod -w` input parsing for subordinate GID ranges.
  - Encodes expected failure output when the range contains non-numeric characters.

- **Important symbols / configuration**
  - Exact expected message:
    - `usermod: invalid subordinate gid range '100000a-110000'`
  - Key invalid token: `100000a-110000` (`a` makes the start bound non-numeric).

- **Dependencies**
  - Consumed by the surrounding test harness in `tests/subids/39_usermod_-w_invalid_range`.
  - Depends on stable `usermod` stderr wording for assertion matching.

- **Integration role**
  - Acts as a regression guard for CLI validation and error reporting in subordinate ID range handling.
  - Confirms invalid-range detection happens before any successful modification path.

- **Risks**
  - Brittle to message text changes (punctuation/wording/localization) even if behavior remains correct.
  - If tests are locale-sensitive, non-`C` locale output could break exact-match checks.

- **Study notes**
  - This fixture demonstrates parser strictness: subordinate range bounds must be purely numeric.
  - Related fixtures in nearby test cases likely cover other malformed range forms (missing bounds, reversed ranges, separators).

