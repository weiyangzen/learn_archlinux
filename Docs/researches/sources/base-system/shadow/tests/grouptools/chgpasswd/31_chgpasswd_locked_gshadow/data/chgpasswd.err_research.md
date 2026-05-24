# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/data/chgpasswd.err

Source group: `group-005741-c0fb28d5964d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/data/chgpasswd.err`

- **Purpose**
  - Golden stderr fixture for a `chgpasswd` test case where `/etc/gshadow` is considered locked by a stale lock file.
  - Verifies user-facing error messaging when lock acquisition fails due to an existing `/etc/gshadow.lock` with no PID.

- **Important symbols / configuration**
  - Error line 1: `existing lock file /etc/gshadow.lock without a PID`
  - Error line 2: `cannot lock /etc/gshadow; try again later.`
  - Implied lock target: `/etc/gshadow`
  - Implied lock sentinel: `/etc/gshadow.lock`

- **Dependencies**
  - Consumed by the test harness as expected stderr output (exact or near-exact string comparison).
  - Depends on `chgpasswd` lock-handling behavior and message text stability.

- **Integration role**
  - Acts as an assertion artifact in `31_chgpasswd_locked_gshadow`, ensuring stale-lock handling is correctly surfaced and operation aborts safely.
  - Helps prevent regressions in concurrency/locking error paths for group password updates.

- **Risks**
  - Brittle to wording/punctuation/path changes in upstream `chgpasswd` messages.
  - Locale/i18n differences could break comparisons if tests are not forced to C locale.
  - Environment-specific paths would invalidate fixture if lock locations are configurable in test context.

- **Study notes**
  - This file indicates the test is focused on stale lock metadata (missing PID), not an active competing process.
  - If this test fails after upstream updates, check whether failure is semantic (behavior changed) or only textual (message drift).

