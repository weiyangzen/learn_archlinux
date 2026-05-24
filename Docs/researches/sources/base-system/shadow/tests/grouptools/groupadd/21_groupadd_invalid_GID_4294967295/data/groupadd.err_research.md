# Research: sources/base-system/shadow/tests/grouptools/groupadd/21_groupadd_invalid_GID_4294967295/data/groupadd.err

Source group: `group-006093-324b860e3718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/21_groupadd_invalid_GID_4294967295/data/groupadd.err`

- **Purpose**: Golden stderr fixture for a negative `groupadd` test case. It asserts that passing GID `4294967295` is rejected.
- **Important symbols/configuration**:
  - Literal expected output: `groupadd: invalid group ID '4294967295'`
  - Test semantic: boundary/overflow-style invalid GID input (`2^32 - 1`).
- **Dependencies**:
  - `groupadd` CLI validation path for `-g`/group ID parsing.
  - Test harness logic that compares command stderr to this fixture.
  - Locale/output mode assumptions (message is in English).
- **Integration role**:
  - Acts as an oracle file in `shadow` grouptools tests; likely paired with a script/input that runs `groupadd` and diffs stderr against this exact line.
- **Risks**:
  - **Brittleness to message text changes**: small wording/punctuation changes can fail the test even if behavior is still correct.
  - **Locale sensitivity**: non-C locale could produce translated stderr and break matching.
  - **Platform/build variance**: if numeric range rules change across builds, expected rejection text may drift.
- **Study notes**:
  - Verify companion test driver for forced locale (`LC_ALL=C`) and exact-match vs regex matching.
  - Check adjacent invalid-GID tests to confirm intended boundary policy (signed/unsigned limits, max accepted GID).

