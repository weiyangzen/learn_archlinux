# Research: sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/data/useradd.err

Source group: `group-007057-5c08f0837841`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/data/useradd.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case validating `useradd` behavior when `/etc/subgid` is lock-blocked by a stale lock file.

**Important symbols / configuration**
- Lock path: `/etc/subgid.lock`
- Target database: `/etc/subgid`
- Expected diagnostics:
  - `existing lock file ... without a PID`
  - `cannot lock /etc/subgid; try again later.`
- Implies lockfile format check includes PID presence/validity.

**Dependencies**
- Produced by `useradd` lock-handling code in the `subids` flow.
- Consumed by test harness under `tests/subids/20_useradd_locked_subgid` (likely compared verbatim to actual stderr).

**Integration role**
- Ensures regression coverage for stale lock handling in subordinate GID allocation path.
- Confirms user-facing error messaging and retry guidance remain stable.

**Risks**
- Brittle to wording/punctuation/localization changes (exact-text fixture).
- Path-specific assumptions (`/etc/subgid*`) may break in environments with redirected config roots unless harness isolates paths.

**Study notes**
- Pair with corresponding test script/input files in the same case directory to confirm:
  - how stale lock is created,
  - expected exit status,
  - whether both lines are mandatory and order-sensitive.

