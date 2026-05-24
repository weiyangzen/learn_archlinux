# Research: sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/data/useradd.err

Source group: `group-007013-19c4dea4f4a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/data/useradd.err`

- **Purpose**: Expected `stderr` fixture for a Shadow `useradd` subids test case where subordinate group ID allocation fails because no unique sub-GID range is available.
- **Important symbols/configuration**:
  - Literal error lines:
    - `useradd: Can't get unique subordinate GID range`
    - `useradd: can't create subordinate group IDs`
  - The exact casing/punctuation likely matters if the test does string comparison.
- **Dependencies**:
  - `useradd` error-message behavior in Shadow.
  - Test harness logic that captures and validates `stderr` against this file.
  - Locale/message catalog state (if tests are not forced to `C` locale, text fixtures can drift).
- **Integration role**: Acts as a golden-output artifact for the `09_useradd_no_more_subgids_start` scenario, validating failure-path diagnostics for subordinate GID provisioning.
- **Risks**:
  - Brittle against upstream wording/capitalization changes.
  - Potential locale sensitivity if message translation is enabled.
  - Might miss semantic regressions if test only checks text and not exit code/side effects.
- **Study notes**:
  - Cross-check paired expected files (`stdout`, exit status, setup data) for full test intent.
  - Verify whether this case specifically targets `SUB_GID_*` exhaustion/start-boundary behavior implied by the test name.


