# Research: sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/data/usage.out

Source group: `group-007892-43f0ed55ee62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/49_useradd-G_invalid_group/data/usage.out`

- **Purpose**: Golden-output fixture for a `useradd` test case validating behavior when `-G` references a non-existent supplementary group.
- **Important symbols/configuration**:
  - Literal expected stderr text: `useradd: group 'cdromm' does not exist`
  - Group token under test: `cdromm` (intentionally invalid typo-like name).
- **Dependencies**:
  - Consumed by the test harness for `shadow` `useradd` usertools tests.
  - Depends on stable `useradd` error-message formatting (exact string match likely).
- **Integration role**:
  - Acts as an assertion artifact for test `49_useradd-G_invalid_group`, ensuring invalid group handling is rejected and clearly reported.
- **Risks**:
  - **Brittle exact-match coupling**: message wording/punctuation changes upstream can fail test without behavior regression.
  - **Locale sensitivity**: if tests run under non-C locale and output is translated, fixture mismatch may occur.
- **Study notes**:
  - Check companion test driver/input files to confirm whether comparison is strict byte-for-byte or regex-based.
  - Verify CI/test environment enforces consistent locale (commonly `LC_ALL=C`) to keep this fixture reliable.

