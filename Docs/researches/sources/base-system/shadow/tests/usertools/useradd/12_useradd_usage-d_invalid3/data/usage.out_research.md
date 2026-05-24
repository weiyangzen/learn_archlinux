# Research: sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/data/usage.out

Source group: `group-007744-d6185d182f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/data/usage.out`

- **Purpose**
  - Captures the expected `useradd` error output for a negative-usage test where `-d` (home directory) is invalid.
  - Acts as a golden output fixture for test comparison.

- **Important symbols / configuration**
  - Error string: `useradd: invalid home directory 'home/nobody'`
  - Key invalid value: `home/nobody` (relative path, missing leading `/`), indicating home directory validation requires an absolute path.

- **Dependencies**
  - Indirectly depends on:
    - `useradd` validation behavior from the Shadow `usertools` implementation.
    - Test harness logic that compares actual stderr/stdout against `data/usage.out`.

- **Integration role**
  - Used by test case `12_useradd_usage-d_invalid3` to confirm CLI error handling and message stability for invalid `-d` input.
  - Helps prevent regressions in argument validation and user-facing diagnostics.

- **Risks**
  - **Brittle string matching**: any wording/punctuation/localization change in `useradd` can fail the test even if behavior is still correct.
  - If validation rules change (e.g., accepting relative paths), this fixture becomes outdated and must be updated intentionally.

- **Study notes**
  - This fixture encodes both policy and UX contract: reject non-absolute home directories and emit a precise error.
  - When investigating related failures, check companion test driver inputs for `-d home/nobody` and whether locale is forced to a stable value (typically `C`).

