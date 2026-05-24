# Research: sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/data/newusers.list

Source group: `group-006716-3af518c7bd97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/data/newusers.err`

- **Purpose**: Golden stderr for a negative `newusers` test case where a referenced group is present as a shadow-group concept but missing from `/etc/group`.
- **Important symbols/messages**:
  - `group 'bar' is a shadow group, but does not exist in /etc/group`
  - `line 1: can't create group`
  - `error detected, changes ignored`
- **Dependencies**:
  - `newusers` error-reporting behavior and wording.
  - Test fixture state for `/etc/group` (and likely `/etc/gshadow`) in this scenario.
- **Integration role**:
  - Used by the test harness as expected failure output to verify validation, abort behavior, and transactional rollback semantics.
- **Risks**:
  - Highly brittle to message wording/format/order changes (including localization or minor punctuation edits).
  - Coupled to line-numbered diagnostics (`line 1`), so input format changes can break expectation.
- **Study notes**:
  - Confirms the intended invariant: shadow-group metadata must not exist without a primary `/etc/group` entry.
  - Pair with surrounding fixture files to verify exactly how `/etc/gshadow` is pre-seeded.

## FILE: `sources/base-system/shadow/tests/newusers/32_create_user_error_gshadow_group_exists/data/newusers.list`

- **Purpose**: Input record for `newusers` that triggers the above failure path.
- **Important symbols/configuration**:
  - Record: `foo:fooPass::bar:User Foo - Gecos Field::/bin/sh`
  - `bar` appears in the group field, driving group resolution/creation logic.
  - Empty UID/home fields rely on defaults handled by `newusers`.
- **Dependencies**:
  - `newusers` list parser (`:`-separated fields, positional semantics).
  - Test environment account/group databases used during execution.
- **Integration role**:
  - Minimal one-line reproducer bound to `line 1` diagnostics in `newusers.err`.
  - Drives the test case named `...gshadow_group_exists`, specifically the group consistency check.
- **Risks**:
  - Field-position mistakes are easy to miss and can silently change exercised code path.
  - Embedded plaintext password token is test-only but could be confusing if reused outside fixtures.
- **Study notes**:
  - Keep this file and `newusers.err` synchronized; adding/removing lines changes expected line references.
  - To deepen analysis, inspect sibling fixture files defining `/etc/group` and `/etc/gshadow` state for this case.

