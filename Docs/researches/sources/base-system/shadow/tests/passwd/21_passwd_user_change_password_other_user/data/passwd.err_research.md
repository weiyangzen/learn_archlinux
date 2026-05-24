# Research: sources/base-system/shadow/tests/passwd/21_passwd_user_change_password_other_user/data/passwd.err

Source group: `group-006901-b02f3d056daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/21_passwd_user_change_password_other_user/data/passwd.err`

- **Purpose**
  - Golden stderr fixture for a `shadow` `passwd` test case where one user attempts to change another user’s password without permission.
  - Encodes the expected authorization failure message.

- **Important symbols / configuration**
  - Literal expected output:
    - `passwd: You may not view or modify password information for foo1.`
  - Username token `foo1` is part of the assertion surface and likely tied to test setup data.

- **Dependencies**
  - Consumed by the surrounding test harness under `tests/passwd/...` (comparison against actual `passwd` stderr).
  - Behavior depends on `passwd` permission checks in the Shadow suite and possibly locale/message catalog stability.

- **Integration role**
  - Acts as a regression oracle: verifies non-privileged users cannot inspect/modify another user’s password metadata.
  - Helps ensure security boundary behavior remains intact across changes.

- **Risks**
  - **Brittle string matching**: small upstream wording/punctuation changes can fail tests without functional regressions.
  - **Locale sensitivity**: if tests run under non-English locale, message mismatch may occur unless locale is pinned.
  - Hardcoded user identifier (`foo1`) couples fixture to test data naming.

- **Study notes**
  - Pair with the corresponding test driver and expected exit code to confirm this fixture is checked verbatim vs substring/regex.
  - Validate whether test suite forces `LC_ALL=C`; if not, this fixture is potentially environment-sensitive.

