# Research: sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/data/usage.out

Source group: `group-007740-732cff8b1640`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/11_useradd_usage-d_invalid2/data/usage.out`

**Purpose**
- Golden-output fixture for a `useradd` negative test case.
- Captures the exact stderr text when `useradd` rejects an invalid home directory passed via `-d`.

**Important symbols / configuration**
- Literal diagnostic string:
  - `useradd: invalid home directory '/home/no`
  - `body'`
- The split across lines indicates the tested invalid value contains an embedded newline (`/home/no\nbody`), and output matching likely expects this exact formatting.

**Dependencies**
- Depends on `useradd` error-message behavior in the Shadow test harness.
- Coupled to test runner comparison mode (exact text/line matching).

**Integration role**
- Used as expected output for test `11_useradd_usage-d_invalid2`.
- Verifies input validation and user-facing diagnostics for malformed home-directory arguments.

**Risks**
- Brittle against message wording/punctuation changes in `useradd`.
- Potential locale sensitivity if tests are not forced to `C` locale.
- Newline-sensitive fixture: whitespace or line-ending normalization can cause false failures.

**Study notes**
- This file is behavior-spec evidence, not implementation logic.
- When debugging failures, compare stderr capture and locale/line-ending settings before assuming validation logic regressed.

