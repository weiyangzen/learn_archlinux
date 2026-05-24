# Research: sources/base-system/shadow/tests/usertools/useradd/52_useradd-U_group_already_exist/data/usage.out

Source group: `group-007904-33432db9875a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/52_useradd-U_group_already_exist/data/usage.out`

**Purpose**
- Captures the expected stderr/usage message for a `useradd` test case where `-U` requests user-private group creation, but the target group name already exists.

**Important Symbols / Configuration**
- Literal diagnostic text:
  - `useradd: group foo exists - if you want to add this user to that group, use -g.`
- Implies test fixture uses group name `foo`.
- Encodes behavioral guidance: prefer `-g` (existing primary group) instead of `-U` (create new group).

**Dependencies**
- Consumed by the Shadow test harness as a golden-output file (string comparison against actual `useradd` output).
- Depends on `useradd` message formatting remaining stable (wording, punctuation, spacing).

**Integration Role**
- Serves as an assertion artifact in `52_useradd-U_group_already_exist`, validating UX/error-path behavior for conflicting group creation semantics.
- Helps prevent regressions in CLI diagnostics and option guidance.

**Risks**
- Brittle to upstream wording/i18n changes; even minor text edits can fail tests without behavioral regressions.
- Locale-sensitive environments could break exact-match expectations if output is translated.

**Study Notes**
- This file documents policy intent: existing group + `-U` is treated as conflict, and user is instructed toward `-g`.
- When reviewing related tests, check whether harness enforces `LC_ALL=C` and exact vs substring matching to gauge brittleness.

