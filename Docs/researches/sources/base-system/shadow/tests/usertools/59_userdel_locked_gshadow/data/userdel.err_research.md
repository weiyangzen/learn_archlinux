# Research: sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/data/userdel.err

Source group: `group-007545-719beb4860bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/data/userdel.err`

### Purpose
Expected `stderr` fixture for a Shadow test case where `userdel` encounters an existing `/etc/gshadow.lock` that has no PID metadata. It documents the exact failure messaging path for lock-handling in this scenario.

### Important symbols / configuration
- Error text (exact match target):
  - `userdel: existing lock file /etc/gshadow.lock without a PID`
  - `userdel: cannot lock /etc/gshadow; try again later.`
- Implied lock target: `/etc/gshadow` via `/etc/gshadow.lock`.
- Test identity from path: `usertools/59_userdel_locked_gshadow` (locked gshadow case).

### Dependencies
- Consumed by test harness logic that compares actual `userdel` stderr to this file.
- Depends on stable wording from `userdel`/Shadow error-reporting code and locale assumptions (likely C/English output).

### Integration role
Acts as a golden output artifact in regression testing:
- Verifies `userdel` detects malformed/stale lock files (no PID).
- Verifies operation aborts with the expected “try again later” lock failure path.

### Risks
- Brittle against upstream wording changes, punctuation differences, or localization.
- Environment-dependent if tests are not forced to a deterministic locale.
- If lock-path behavior changes (different file/message), this fixture can fail even when behavior is otherwise acceptable.

### Study notes
- This file is data-only; behavioral logic lives in `userdel` lock-management code and test driver scripts.
- Useful anchor for tracing lock-file error handling around `/etc/gshadow` deletion workflows.

