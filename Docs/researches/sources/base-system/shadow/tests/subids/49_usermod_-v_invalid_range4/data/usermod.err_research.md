# Research: sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/data/usermod.err

Source group: `group-007173-4ca86f2b658b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/data/usermod.err`

- **Purpose**: Captures the expected stderr output for a negative test case where `usermod` is given an invalid subordinate UID range.
- **Important symbols/configuration**:
  - Error text: `usermod: invalid subordinate uid range '-100000-110000'`
  - Invalid token under test: `-100000-110000` (negative start value in range syntax).
- **Dependencies**:
  - Depends on `usermod` range validation behavior in the Shadow suite’s subid handling.
  - Consumed by the test harness as a golden stderr fixture (exact/near-exact string match likely).
- **Integration role**:
  - Acts as an assertion artifact for test `49_usermod_-v_invalid_range4`, ensuring CLI input validation rejects malformed subordinate UID ranges and emits the expected diagnostic.
- **Risks**:
  - Fragile to wording/punctuation changes in upstream error messages.
  - Locale/i18n differences could break strict string comparisons if tests are not locale-pinned.
- **Study notes**:
  - This fixture confirms at least one invalid-range rule: subordinate UID ranges must not begin with a negative value.
  - To fully understand parser rules, pair with sibling fixtures/cases (`invalid_range*`) and the corresponding test driver script.

