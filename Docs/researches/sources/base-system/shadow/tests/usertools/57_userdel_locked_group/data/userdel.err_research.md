# Research: sources/base-system/shadow/tests/usertools/57_userdel_locked_group/data/userdel.err

Source group: `group-007537-354e06ef8eb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/data/userdel.err`

**Purpose**
- Golden error-output fixture for a `shadow` test case where `userdel` encounters a pre-existing `/etc/group.lock` file that has no PID.
- Verifies that `userdel` fails safely and emits the expected two-line diagnostic.

**Important symbols / configuration**
- Literal messages under test:
  - `existing lock file /etc/group.lock without a PID`
  - `cannot lock /etc/group; try again later.`
- Implies test setup creates a malformed or stale lock condition in `/etc/group.lock`.

**Dependencies**
- Consumed by the test harness for `tests/usertools/57_userdel_locked_group` (likely compared against captured stderr).
- Behavior depends on `userdel` lock-handling logic and exact wording in `shadow` sources.

**Integration role**
- Acts as regression protection for concurrency/locking safety in account database updates.
- Ensures tooling does not proceed when lock state is unsafe or ambiguous.

**Risks**
- Brittle to upstream wording, punctuation, or path-format changes (string-exact comparisons).
- Locale/i18n differences could break tests if stderr is not forced to a fixed locale.
- Environment variance (alternate lock paths) could invalidate fixture assumptions.

**Study notes**
- This file is expected-output data, not executable logic.
- To understand failure path fully, pair with:
  - the corresponding test script in `57_userdel_locked_group`
  - `userdel`/common lock-management implementation in `shadow` utilities.

