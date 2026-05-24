# Research: sources/base-system/shadow/tests/usertools/01/06_useradd_invalid_named_primary_group/useradd.err

Source group: `group-007282-939bf5dd0f05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/01/06_useradd_invalid_named_primary_group/useradd.err`

- **Purpose**: Golden stderr fixture for a `useradd` negative test case where a named primary group is invalid/nonexistent.
- **Important symbols/configuration**:  
  - Exact expected line: `useradd: group 'nekral' does not exist`
  - Group token under test: `nekral` (intentionally missing group name).
- **Dependencies**:  
  - `useradd` from shadow user-management tools.  
  - Test harness logic that captures and compares stderr output to this file.
- **Integration role**:  
  - Acts as an assertion artifact in `tests/usertools/01/06_useradd_invalid_named_primary_group/`; test passes only if runtime stderr matches this text (including wording/punctuation/newline behavior expected by harness).
- **Risks**:  
  - Fragile against upstream message wording/localization changes.  
  - Locale differences could break strict string comparison.  
  - Minor formatting drift (quotes, spacing, trailing newline) may cause false failures.
- **Study notes**:  
  - This fixture verifies error-path UX and validation behavior, not account creation logic.  
  - When debugging failures, check locale/environment and the exact `useradd` version/message templates first.

