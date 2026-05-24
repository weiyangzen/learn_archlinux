# Research: sources/base-system/shadow/tests/chage/12_chsh_usage-l_invalid_user2/data/usage.out

Source group: `group-004583-51e07e18f601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/12_chsh_usage-l_invalid_user2/data/usage.out`

- **Purpose**: Golden output fixture for a Shadow test case validating `chage` behavior when invoked with `-l` for a non-existent user.
- **Important symbols/configuration**:
  - Literal diagnostic text: `chage: user 'foo' does not exist in /etc/passwd`
  - Username under test: `foo`
  - Implied account database path: `/etc/passwd`
- **Dependencies**:
  - `chage` error-reporting format must remain stable enough for string comparison.
  - Test harness likely compares this file verbatim against command stderr/stdout.
  - User database state in test environment must not contain `foo`.
- **Integration role**:
  - Acts as expected-output data for a negative-path test in the `shadow` suite.
  - Helps detect regressions in argument handling, user lookup, and user-facing diagnostics.
- **Risks**:
  - **Brittle matching**: small wording/punctuation/localization changes can fail tests without functional regressions.
  - **Environment sensitivity**: localization (`LANG`) or NSS/user lookup behavior could alter message text/path.
- **Study notes**:
  - Check adjacent test driver script to confirm whether comparison is exact, regex-based, and whether stderr is captured.
  - Verify if test suite forces `LC_ALL=C`; if not, this fixture is locale-fragile.
  - Filename mentions `chsh` while content is `chage`; worth checking if this is intentional naming legacy or a potential mislabel.

