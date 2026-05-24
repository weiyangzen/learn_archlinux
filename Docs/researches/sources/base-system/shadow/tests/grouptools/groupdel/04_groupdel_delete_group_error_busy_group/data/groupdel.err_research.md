# Research: sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/data/groupdel.err

Source group: `group-006132-1fe2d5c9bb06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/data/groupdel.err`

- **Purpose**: Expected stderr fixture for a `groupdel` negative test where deletion must fail because the target group is a user’s primary group.
- **Important symbols/configuration**:  
  - Literal expected message: `groupdel: cannot remove the primary group of user 'bar'`
  - Encodes both the failing condition (primary group in use) and the affected username (`bar`).
- **Dependencies**:  
  - Consumed by the test harness for `groupdel` (likely exact/normalized stderr comparison).  
  - Depends on matching `groupdel` message wording from the shadow build under test.
- **Integration role**:  
  - Validates safety behavior in group-management tooling: primary groups must not be deleted while assigned as primary to a user.
- **Risks**:  
  - **Brittle to message text changes** (wording, quoting, punctuation, localization/i18n).  
  - Username-specific fixture (`bar`) requires test data setup consistency.
- **Study notes**:  
  - This file is assertion data, not executable logic.  
  - If tests fail here, first check whether behavior regressed or only stderr phrasing changed.

