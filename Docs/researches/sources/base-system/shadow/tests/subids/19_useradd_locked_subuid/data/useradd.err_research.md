# Research: sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/data/useradd.err

Source group: `group-007053-845156614f4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/data/useradd.err`

**Purpose**  
Expected `stderr` fixture for a `useradd` subids test case where `/etc/subuid` locking fails due to a stale lock file.

**Important symbols / configuration**  
- `useradd` command emits both lines.  
- Lock artifact: `/etc/subuid.lock` (specifically “without a PID”).  
- Target file: `/etc/subuid`.  
- Message sequence:
  1. stale lock diagnostic  
  2. hard failure: `cannot lock /etc/subuid; try again later.`

**Dependencies**  
- Shadow `useradd` lock-handling path for subordinate ID files.  
- Test harness likely does exact stderr text comparison (including punctuation/newlines).

**Integration role**  
- Acts as a golden output file for test `subids/19_useradd_locked_subuid`, validating stale lock detection and refusal to proceed.

**Risks**  
- Brittle against message wording changes, localization, or path changes.  
- Any lock-behavior refactor can break the fixture even if behavior is still acceptable.

**Study notes**  
- Captures a defensive concurrency path: stale lock exists but lacks PID, so `useradd` does not attempt unsafe recovery in this flow.

