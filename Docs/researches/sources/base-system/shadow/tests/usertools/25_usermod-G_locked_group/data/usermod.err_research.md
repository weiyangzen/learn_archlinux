# Research: sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/data/usermod.err

Source group: `group-007409-8ed6c0485e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/data/usermod.err`

**Purpose**
- Golden stderr fixture for a `usermod` test case (`25_usermod-G_locked_group`) that validates behavior when `/etc/group` is lock-blocked.
- Confirms `usermod` reports both the lock-file condition and the final lock failure.

**Important Symbols / Configuration**
- Literal expected lines:
  - `usermod: existing lock file /etc/group.lock without a PID`
  - `usermod: cannot lock /etc/group; try again later.`
- Paths are hardcoded to system group lock artifacts (`/etc/group.lock`, `/etc/group`), so matching is strict and message text-sensitive.

**Dependencies**
- Consumed by the test harness as expected stderr output (likely via diff/compare against actual command stderr).
- Depends on stable `usermod` diagnostic wording in the tested shadow version and locale assumptions (English output).

**Integration Role**
- Acts as an assertion artifact for negative-path locking logic in user/group management tooling.
- Helps ensure lock-handling regressions are caught (especially stale lock file handling without PID metadata).

**Risks**
- Fragile against upstream message wording changes, punctuation changes, or localization differences.
- Absolute path text in errors means platform or patch variants could cause false negatives.
- Multi-line ordering is significant; altered emission order may fail test even if behavior is functionally correct.

**Study Notes**
- This file encodes expected *user-facing diagnostics*, not functional state changes.
- When reviewing failures, first distinguish:
  - real lock behavior regression vs.
  - message-format drift.
- If updating for new shadow versions, preserve semantic checks (stale lock warning + lock refusal), even if exact strings change.

