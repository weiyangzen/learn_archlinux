# Research: sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/data/usage.out

Source group: `group-007900-af32e6586927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/data/usage.out`

- **Purpose**
  - Captures the expected stderr/stdout text when `useradd` is run for an already-existing user (`foo`) in test `51_useradd_already_exist`.

- **Important symbols / configuration**
  - Literal diagnostic string: `useradd: user 'foo' already exists`
  - Username fixture value: `foo`
  - No other parameters or environment details are present in this artifact.

- **Dependencies**
  - Depends on `useradd` error-message formatting in the Shadow suite.
  - Used by the surrounding test harness as a golden output file for comparison.

- **Integration role**
  - Acts as an assertion oracle: test passes when command output matches this exact line.
  - Confirms duplicate-user handling path is exercised and user-facing message is emitted.

- **Risks**
  - Brittle to wording/punctuation/localization changes in `useradd`.
  - Any upstream message tweak can fail tests without behavioral regression.

- **Study notes**
  - This file alone verifies message text, not exit code or side effects.
  - To fully understand behavior, pair with the test driver script and expected status-code file(s) in the same test case.

