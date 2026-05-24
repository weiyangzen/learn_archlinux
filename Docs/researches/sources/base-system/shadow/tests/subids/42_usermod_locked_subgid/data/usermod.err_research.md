# Research: sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/data/usermod.err

Source group: `group-007145-12b88b5e6a5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/42_usermod_locked_subgid/data/usermod.err`

### Purpose
Expected `stderr` fixture for a Shadow test case where `usermod` tries to update subordinate GID mappings but encounters a stale lock on `/etc/subgid`.

### Important Symbols / Configuration
- Message 1: `existing lock file /etc/subgid.lock without a PID`
- Message 2: `cannot lock /etc/subgid; try again later.`
- Implies lockfile format expects a PID; missing PID is treated as invalid/stale-but-blocking state.
- Test context likely tied to subid/subgid handling (`tests/subids/.../usermod_locked_subgid`).

### Dependencies
- `usermod` lock handling code in Shadow utilities.
- Filesystem lock artifacts for `/etc/subgid` and `/etc/subgid.lock`.
- Test harness comparing exact error output (string-sensitive).

### Integration Role
- Serves as golden output to validate failure-path behavior.
- Confirms user-facing diagnostics for lock contention/stale lock conditions are stable and explicit.
- Helps ensure subgid update logic fails safely instead of proceeding under uncertain lock ownership.

### Risks
- Brittle to wording changes, punctuation changes, or path changes in upstream `usermod`.
- Locale/i18n differences could break comparisons if tests are not forced to C locale.
- If lock semantics evolve (e.g., auto-cleaning stale locks), this fixture may become outdated.

### Study Notes
- This file alone shows behavior expectations, not lockfile creation/cleanup logic.
- To fully understand intent, cross-read the corresponding test driver and setup data in the same test directory.
- Useful marker for identifying regressions in lock conflict messaging and subgid safety checks.

