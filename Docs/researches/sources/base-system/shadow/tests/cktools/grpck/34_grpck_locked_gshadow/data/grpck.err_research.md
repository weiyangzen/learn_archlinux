# Research: sources/base-system/shadow/tests/cktools/grpck/34_grpck_locked_gshadow/data/grpck.err

Source group: `group-004938-4591d580a4a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/34_grpck_locked_gshadow/data/grpck.err`

**Purpose**
- Golden-error fixture for a `grpck` test case where `/etc/gshadow.lock` exists but has no PID.
- Captures the exact expected stderr output to validate lock-handling behavior.

**Important symbols / configuration**
- Lock path: `/etc/gshadow.lock`
- Target file lock attempt: `/etc/gshadow`
- Key error strings:
  - `existing lock file ... without a PID`
  - `cannot lock ... try again later`
- Implies test scenario configuration: pre-created stale/invalid lock file with missing PID metadata.

**Dependencies**
- Depends on `grpck` message format from shadow’s `cktools/grpck` implementation.
- Depends on test harness doing strict/near-strict stderr comparison against this fixture.
- Indirect dependency on locale/message language being fixed (English) for deterministic output.

**Integration role**
- Acts as an assertion artifact in test `34_grpck_locked_gshadow`, proving `grpck` refuses to proceed when lock state is ambiguous.
- Helps prevent regressions in file-lock safety logic around group shadow database operations.

**Risks**
- Fragile to wording/punctuation changes in upstream diagnostics.
- Locale changes or i18n-enabled test environments can break matching.
- Path hardcoding (`/etc/...`) can be sensitive if test harness doesn’t virtualize paths consistently.

**Study notes**
- This file documents expected behavior, not implementation logic.
- To understand semantics, inspect corresponding test driver/setup in the same case directory (how lock file is created and checked).
- Useful for tracing safety guarantees: stale lock without PID is treated as non-recoverable in this code path.

