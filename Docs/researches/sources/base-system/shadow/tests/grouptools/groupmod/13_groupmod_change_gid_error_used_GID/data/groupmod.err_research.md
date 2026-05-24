# Research: sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/data/groupmod.err

Source group: `group-006212-9ddabe0f5715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/13_groupmod_change_gid_error_used_GID/data/groupmod.err`

- **Purpose**: Captures expected stderr output for a negative `groupmod` test where changing a group’s GID fails because the target GID is already in use.
- **Important symbols/configuration**: The key literal is `groupmod: GID '1001' already exists`. The quoted numeric value (`1001`) is the conflict trigger and likely part of fixed test fixture setup.
- **Dependencies**: Depends on `groupmod` error-message behavior from the shadow suite and locale/stderr formatting stability. Also depends on test data provisioning where GID `1001` is pre-existing.
- **Integration role**: Serves as a golden error-output artifact for test case `13_groupmod_change_gid_error_used_GID`; test harness likely compares command stderr against this file to validate correct failure path.
- **Risks**: Brittle against upstream wording changes, punctuation/quoting differences, localization, or distro patches that alter message text without changing semantics.
- **Study notes**: This file confirms the policy: duplicate GID assignment must be rejected with explicit collision messaging. When debugging failures, check locale, exact stderr normalization, and fixture ordering that ensures GID `1001` is occupied before invocation.

