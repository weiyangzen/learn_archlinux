# Research: sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/data/groupmod.err

Source group: `group-006252-f529f7eaa091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/24_groupmod_change_gid_and_name_error_locked_gshadow/data/groupmod.err`

**Purpose**
- Golden stderr fixture for a `groupmod` negative test case where `/etc/gshadow` is already lock-blocked.
- Verifies that lock-handling failure is surfaced with the expected user-facing diagnostics.

**Important symbols / configuration**
- Path tokens in output: `/etc/gshadow.lock` and `/etc/gshadow`.
- Key condition encoded by message text: lock file exists **without a PID**.
- Expected error sequence:
  1. `existing lock file ... without a PID`
  2. `cannot lock ...; try again later.`

**Dependencies**
- Consumed by the test harness for `groupmod` case `24_groupmod_change_gid_and_name_error_locked_gshadow`.
- Implicit dependency on deterministic stderr matching (exact wording/order likely asserted).

**Integration role**
- Acts as the reference output for regression protection around group database locking behavior.
- Confirms both low-level lock-state detection and high-level retry guidance are emitted.

**Risks**
- Brittle against upstream message wording/punctuation/i18n changes.
- Environment-sensitive if tests run with localization enabled (stderr text mismatch).
- If lock-path semantics change (alternate lock strategy), fixture may become stale.

**Study notes**
- This file is not executable logic; it documents expected CLI behavior under a specific lock corruption/leftover-lock scenario.
- Useful for tracing error-contract stability across shadow `groupmod` changes, especially around gshadow lock recovery paths.

