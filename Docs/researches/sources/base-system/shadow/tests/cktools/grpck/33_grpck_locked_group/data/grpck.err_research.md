# Research: sources/base-system/shadow/tests/cktools/grpck/33_grpck_locked_group/data/grpck.err

Source group: `group-004934-8e131a982ed3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/33_grpck_locked_group/data/grpck.err`

**Purpose**
- Captures expected `grpck` stderr output for a test case where group database locking fails due to a stale/invalid lock file.

**Important symbols / configuration**
- `/etc/group.lock`: lockfile checked by `grpck` before editing/validating group data.
- `/etc/group`: target group database that `grpck` attempts to lock.
- Message detail `without a PID` indicates the lock file exists but does not contain owner-process info, treated as unusable/stale.

**Dependencies**
- Depends on `grpck` lock-handling behavior and exact diagnostic strings emitted by the Shadow tools implementation.
- Likely consumed by a test harness doing golden-output comparison against stderr.

**Integration role**
- Serves as the canonical error fixture for test scenario `33_grpck_locked_group`.
- Verifies two-step failure reporting:
  1. detection of malformed/stale lock state,
  2. refusal to proceed with locking `/etc/group`.

**Risks**
- Fragile to wording changes in `grpck` diagnostics (localization, punctuation, path formatting).
- Environment differences could break strict-match tests if lockfile path or messaging is platform-patched.

**Study notes**
- This fixture documents intended safety behavior: fail closed on ambiguous lock ownership rather than force access.
- When reviewing related tests, check whether they assert both lines and ordering, since ordering conveys root-cause then action outcome.

