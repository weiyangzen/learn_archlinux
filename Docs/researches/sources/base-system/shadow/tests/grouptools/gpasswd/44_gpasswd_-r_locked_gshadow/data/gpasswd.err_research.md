# Research: sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/data/gpasswd.err

Source group: `group-005913-15cf486364e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/data/gpasswd.err`

**Purpose**
- This file is a fixture containing the expected `stderr` output for a `gpasswd` test case where `/etc/gshadow` is already locked by a stale lock file (`/etc/gshadow.lock`) that has no PID.
- It validates failure-path behavior and user-facing diagnostics for lock acquisition.

**Important symbols / configuration**
- Path literals in output: `/etc/gshadow.lock` and `/etc/gshadow`.
- Error conditions encoded by text:
  - “existing lock file … without a PID”
  - “cannot lock …; try again later.”
- Test identity (from path): `44_gpasswd_-r_locked_gshadow` implies this is tied to `gpasswd -r` behavior under lock contention.

**Dependencies**
- Consumed by the test harness for output comparison (likely exact or line-based match against `stderr`).
- Depends on `gpasswd` emitting stable wording for this specific lock error path.

**Integration role**
- Acts as a regression guard for locking semantics in shadow group tools.
- Ensures stale-lock detection and refusal to proceed are both surfaced correctly to operators/scripts.

**Risks**
- Brittle to wording changes, punctuation changes, or path localization in `gpasswd` messages.
- If localization is enabled in tests, exact English fixture matching can fail unexpectedly.
- Minor upstream message refactors could break tests without functional regressions.

**Study notes**
- This fixture suggests a two-step diagnostic flow: detect malformed/stale lock metadata, then abort lock attempt.
- When reviewing related tests, check whether they pin locale (e.g., `LC_ALL=C`) and whether lockfile cleanup behavior is tested separately from message text.

