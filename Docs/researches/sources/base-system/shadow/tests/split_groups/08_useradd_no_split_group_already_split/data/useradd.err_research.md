# Research: sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/data/useradd.err

Source group: `group-006933-9338153731a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/data/useradd.err`

### Purpose
Golden stderr fixture for a `shadow` test case where `useradd` is run while `/etc/group` already has split/duplicate entries for the same group name (`foo`). It captures the expected failure path and diagnostic text.

### Important symbols / configuration
- Group name in error: `foo`
- Referenced file: `/etc/group`
- Recommended repair tools in message: `pwck` or `grpck`
- Error sequence:
  1. Duplicate group-name detection
  2. `useradd` aborts preparing new `/etc/group` entry

### Dependencies
- Consumed by test harness logic that compares actual `useradd` stderr against this fixture.
- Implicit dependency on exact `useradd` message wording from the tested `shadow` build/version.

### Integration role
- Acts as a regression oracle for the scenario `08_useradd_no_split_group_already_split`.
- Ensures invalid pre-existing group database state is detected and that `useradd` fails with the expected diagnostics.

### Risks
- Brittle to upstream text changes (punctuation/wording/localization) even if behavior is still correct.
- Hardcoded `/etc/group` path can fail in environments with patched message formats.
- If tests do strict full-string matching, minor output differences may cause false negatives.

### Study notes
- This fixture indicates the test is validating both semantic failure and user-facing remediation guidance.
- The phrase “Multiple entries named …” suggests name-level uniqueness checks trigger before entry creation logic.
- If maintaining tests across versions, consider whether matching strategy should tolerate benign message drift.

