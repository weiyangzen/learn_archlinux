# Research: sources/base-system/shadow/tests/newusers/56_locked_gshadow/data/newusers.list

Source group: `group-006812-bc6c3b0ab0f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/data/newusers.list`

- **Purpose:** Test input data for `newusers` in scenario `56_locked_gshadow`.
- **Important symbols/configuration:** Single account record:
  - `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
  - Uses colon-separated `newusers` fields, with several empty/defaulted fields and shell set to `/bin/sh`.
- **Dependencies:** Consumed by the `newusers` test invocation; behavior depends on `shadow`’s `newusers` parser and account-update flow.
- **Integration role:** Provides minimal user-creation payload while the test’s main condition is lock handling on gshadow files.
- **Risks:** Empty fields rely on tool defaults; format-sensitive parsing means even small delimiter changes could alter behavior.
- **Study notes:** This file is not asserting lock behavior directly; it supplies valid-enough input so the test can reach the lock-failure path.

## FILE: `sources/base-system/shadow/tests/newusers/56_locked_gshadow/data/usage.out`

- **Purpose:** Expected diagnostic output for the locked-gshadow failure case.
- **Important symbols/configuration:** Exact expected messages:
  - `newusers: existing lock file /etc/gshadow.lock without a PID`
  - `newusers: cannot lock /etc/gshadow; try again later.`
- **Dependencies:** Matched against `newusers` runtime stderr/stdout by the test harness; depends on lockfile logic and message text in `shadow`.
- **Integration role:** Defines pass/fail criteria for scenario `56_locked_gshadow` by validating the specific lock error path.
- **Risks:** Brittle to message wording/punctuation/path changes and possibly localization differences if test environment is not fixed to C/English.
- **Study notes:** Confirms two-step failure reporting: stale/invalid lockfile detection first, then lock acquisition failure.

