# Research: sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/data/usage.out

Source group: `group-007756-89df74c2aff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/data/usage.out`

- **Purpose**: Captures the expected stderr/usage message when `useradd` is invoked with `-e` in an environment where shadow passwords are unavailable.
- **Important symbols/configuration**: The key string is exactly  
  `useradd: shadow passwords required for -e`  
  This is the assertion target for the related test case.
- **Dependencies**: Depends on `useradd` runtime behavior and build/runtime configuration around shadow password support and presence of shadow-related files.
- **Integration role**: Acts as a golden output fixture in the `shadow` test suite (`15_useradd_usage-e_no_shadow_file`), verifying correct validation/error handling for option `-e`.
- **Risks**:
  - Fragile against upstream wording/punctuation changes in diagnostics.
  - Locale/output-language differences could break strict text matching if tests are not locale-pinned.
- **Study notes**:
  - `-e` (account expiration date) is treated as requiring shadow password infrastructure in this scenario.
  - This fixture confirms failure mode messaging, not exit code or side effects (those must be checked elsewhere in the test).

