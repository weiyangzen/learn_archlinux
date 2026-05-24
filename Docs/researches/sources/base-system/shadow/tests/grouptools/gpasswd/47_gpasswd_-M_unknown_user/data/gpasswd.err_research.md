# Research: sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/data/gpasswd.err

Source group: `group-005925-8d9d726890e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/47_gpasswd_-M_unknown_user/data/gpasswd.err`

- **Purpose**: Golden stderr fixture for a `gpasswd -M` negative test case where the member list contains an unknown user.
- **Important symbols/configuration**: Exact message text is the key contract:
  - `gpasswd: user 'foooo' does not exist`
  The quoted username and wording likely must match expected output exactly.
- **Dependencies**: Consumed by the shadow test harness for `gpasswd` (comparison against actual stderr). Depends on locale/stderr normalization assumptions (typically C/POSIX locale in test env).
- **Integration role**: Verifies user-validation behavior in group member assignment flow (`-M`) and guards against regressions in diagnostic messaging for nonexistent accounts.
- **Risks**:
  - Fragile to wording/punctuation changes in upstream `gpasswd`.
  - Locale differences can break match if tests are not locale-pinned.
  - Username token (`foooo`) is test-data-specific; changing paired input without updating this fixture will fail tests.
- **Study notes**: Treat as a strict expected-output artifact, not logic. When refactoring diagnostics, update this fixture and corresponding test inputs together.

