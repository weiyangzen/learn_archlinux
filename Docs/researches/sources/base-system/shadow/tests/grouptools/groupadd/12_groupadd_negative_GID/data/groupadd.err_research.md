# Research: sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/data/groupadd.err

Source group: `group-006057-51609acdff21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/data/groupadd.err`

- **Purpose**: Golden stderr fixture for a negative test case validating `groupadd` rejects an invalid negative GID (`-1002`).
- **Important symbols/configuration**:  
  `groupadd: invalid group ID '-1002'` is the exact expected error string; wording and quoting are significant for test matching.
- **Dependencies**: Depends on `groupadd` CLI behavior and the test harness logic that compares captured stderr against this fixture.
- **Integration role**: Part of the `shadow` grouptools test suite (`12_groupadd_negative_GID`), acting as the expected failure output contract for this scenario.
- **Risks**:  
  Fragile to upstream message text changes, localization (`LANG/LC_MESSAGES`), or formatting differences (punctuation/quoting), which can cause false test failures.
- **Study notes**:  
  Confirms that negative numeric IDs are treated as invalid input in this test context. When debugging failures, first check locale and exact stderr normalization rules in the harness.

