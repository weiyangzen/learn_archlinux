# Research: sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/data/useradd.err

Source group: `group-006923-2157edf4bbd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/data/useradd.err`

- **Purpose**
  - Golden stderr fixture for a `shadow` test case.
  - Captures expected failure output when `useradd` encounters duplicate group entries (`foo`) in `/etc/group`.

- **Important symbols / configuration cues**
  - Group name: `'foo'`.
  - File path referenced by the program: `/etc/group`.
  - Suggested repair tools in output: `pwck` or `grpck`.
  - Failure line: `useradd: failed to prepare the new /etc/group entry 'foo'`.

- **Dependencies**
  - Runtime behavior of `useradd` from `shadow` utilities.
  - Group database validation semantics (`/etc/group`) and checker tools (`grpck`, `pwck`).
  - Test harness likely compares this file against captured stderr exactly or near-exactly.

- **Integration role**
  - Acts as expected-output data for a negative-path test in `split_groups`.
  - Verifies that duplicate-name group corruption is detected and reported before writing a new group entry.

- **Risks / fragility**
  - String-level fixture may be brittle across:
    - wording changes in `useradd`,
    - localization/i18n differences,
    - minor punctuation or quoting changes.
  - References both `pwck` and `grpck`; future tool guidance changes could break the assertion.

- **Study notes**
  - This fixture confirms the test is about **precondition validation** and **safe abort**, not recovery.
  - The two-line sequence implies:
    1. diagnostic about database inconsistency,
    2. operation-specific abort message from `useradd`.

