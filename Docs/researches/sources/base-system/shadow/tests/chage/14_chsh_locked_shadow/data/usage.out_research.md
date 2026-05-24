# Research: sources/base-system/shadow/tests/chage/14_chsh_locked_shadow/data/usage.out

Source group: `group-004589-9f42a363e357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/14_chsh_locked_shadow/data/usage.out`

**Purpose**
- This appears to be an expected-output fixture for a `shadow` test case where `chage` encounters a pre-existing `/etc/shadow.lock` file that has no PID.
- It documents the exact user-facing error text for this lock-failure path.

**Important symbols / configuration**
- Lock target: `/etc/shadow.lock` and `/etc/shadow`.
- Diagnostic strings:
  - `existing lock file /etc/shadow.lock without a PID`
  - `cannot lock /etc/shadow; try again later.`
- Behavior implied: `chage` validates lock metadata (PID presence) and aborts when lock state is invalid/stale.

**Dependencies**
- Depends on `chage` lock-handling logic and message formatting.
- Test correctness depends on exact stderr wording and line breaks.

**Integration role**
- Serves as a golden output file in the test suite for the locked-shadow scenario.
- Helps prevent regressions in lock conflict handling and user diagnostics.

**Risks**
- Brittle to wording changes, punctuation, or path changes in upstream code.
- Locale/i18n could break strict string matching if tests are not locale-pinned.
- If lock semantics change (e.g., stale-lock recovery), this fixture may become outdated.

**Study notes**
- Treat this file as behavioral contract for one failure mode, not full lock-policy documentation.
- When updating `chage` messages or lock handling, review and intentionally update this fixture alongside related test harness expectations.

