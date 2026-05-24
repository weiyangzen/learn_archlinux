# Research: sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/data/usermod.err

Source group: `group-007417-646e0b080613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/27_usermod-G_locked_gshadow/data/usermod.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case (`27_usermod-G_locked_gshadow`) validating `usermod -G` behavior when `/etc/gshadow` is lock-blocked.
- Captures the exact user-facing failure path for a stale lock file with no PID.

**Important symbols / configuration**
- Error text is exact and likely string-compared by the test harness:
  - `existing lock file /etc/gshadow.lock without a PID`
  - `cannot lock /etc/gshadow; try again later.`
- Paths embedded in output:
  - `/etc/gshadow.lock`
  - `/etc/gshadow`

**Dependencies**
- Depends on `usermod` lock-handling implementation and its stderr wording.
- Depends on test setup that creates a stale or malformed lock state (lock file present, PID absent).

**Integration role**
- Acts as expected-output data in the usertools test suite.
- Helps prevent regressions in:
  - lock-file error detection semantics
  - operator diagnostics during group-shadow update failures

**Risks**
- Brittle against message wording/punctuation changes (even harmless copy edits can fail tests).
- Environment/path hardcoding (`/etc/...`) may require stable test isolation assumptions.
- Localization/i18n differences could break matching if tests are not locale-pinned.

**Study notes**
- Treat as a contract for stderr UX in this failure mode.
- If upstream changes lock diagnostics intentionally, this fixture must be updated in sync with the test expectation logic.

