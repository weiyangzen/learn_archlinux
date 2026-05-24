# Research: sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/data/groupdel.err

Source group: `group-006140-4e5d3b3e7c19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupdel/06_groupdel_delete_group_error_locked_group/data/groupdel.err`

**Purpose**
- Golden stderr fixture for a `groupdel` negative test: verifies behavior when `/etc/group.lock` already exists but does not contain a PID.

**Important symbols / configuration**
- Literal expected messages:
  - `groupdel: existing lock file /etc/group.lock without a PID`
  - `groupdel: cannot lock /etc/group; try again later.`
- Implies test case scenario `06_groupdel_delete_group_error_locked_group` is asserting exact lock-failure diagnostics.

**Dependencies**
- Consumed by the shadow test harness for `grouptools/groupdel` (comparison of actual stderr vs this file).
- Tied to lockfile semantics of `groupdel` and passwd/group database locking implementation.

**Integration role**
- Acts as a regression guard for user-facing error reporting and lock-handling path in `groupdel`.
- Ensures failed deletion under stale/invalid lock conditions is surfaced clearly and aborts safely.

**Risks**
- Brittle to wording/punctuation changes in upstream error strings (can fail tests without behavioral regression).
- Path-specific output (`/etc/group.lock`, `/etc/group`) may differ on patched/dist-specific builds.

**Study notes**
- If this test fails, check whether behavior changed or only message text changed.
- Cross-check sibling test inputs in the same case directory to confirm how the stale lock is created and what exit status is expected.

