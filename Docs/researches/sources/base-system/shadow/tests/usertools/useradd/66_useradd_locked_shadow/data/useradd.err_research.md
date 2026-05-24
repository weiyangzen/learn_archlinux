# Research: sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/data/useradd.err

Source group: `group-007960-d7c0e8ca7210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/66_useradd_locked_shadow/data/useradd.err`

**Purpose**
- Golden stderr fixture for a `useradd` test case where `/etc/shadow.lock` already exists but is invalid (no PID), and `useradd` fails to acquire the shadow lock.

**Important symbols / configuration**
- Literal messages under test:
  - `existing lock file /etc/shadow.lock without a PID`
  - `cannot lock /etc/shadow; try again later.`
- Hardcoded paths imply lock semantics around `/etc/shadow` and companion lock file `/etc/shadow.lock`.

**Dependencies**
- Consumed by the test harness for `shadow`’s `useradd` utility (likely compared against actual stderr).
- Depends on stable wording from `useradd`/libshadow error paths; message text changes will break fixture matching.

**Integration role**
- Validates behavior for stale/corrupt lockfile handling in account-management flows.
- Acts as regression protection so lock contention/error diagnostics remain user-visible and consistent.

**Risks**
- Brittle to upstream message wording, punctuation, or path-format changes.
- Locale/i18n differences could invalidate exact-string matching if tests are not forced to C locale.
- Environment-specific lock behavior may cause mismatch if test setup does not reliably create the “without PID” state.

**Study notes**
- This file is output-only test data, not executable logic.
- To understand full scenario, inspect sibling test driver/setup in `66_useradd_locked_shadow` (how lockfile is created and how stderr is asserted).

