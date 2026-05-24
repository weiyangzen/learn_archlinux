# Research: sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/data/usage.out

Source group: `group-008137-9ad4e5fd5174`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/31_usermod_usage-o_without-u/data/usage.out`

- **Purpose**
  - Captured expected CLI output for a negative `usermod` test case: invoking `-o/--non-unique` without `-u/--uid`.
  - Verifies both the specific validation error and the full usage/help text formatting.

- **Important symbols / configuration**
  - Key assertion string: `usermod: -o flag is only allowed with the -u flag`.
  - Followed by canonical usage line: `Usage: usermod [options] LOGIN`.
  - Contains full option list snapshot (e.g., `-o`, `-u`, `-R`, `-Z`, subordinate ID flags), which implicitly pins expected help surface for this build/config.

- **Dependencies**
  - Depends on `usermod` binary behavior from shadow’s usertools implementation.
  - Depends on test harness comparison logic (likely exact or near-exact match against this fixture).
  - Output content may vary with compile-time features (notably SELinux-related option `-Z`) and potentially localization settings.

- **Integration role**
  - Acts as a golden output fixture under the `31_usermod_usage-o_without-u` test directory.
  - Ensures argument validation precedence: invalid flag combination is reported before normal operation.
  - Also doubles as regression coverage for usage text stability in this error path.

- **Risks**
  - **Brittleness:** Exact text/spacing/line-wrap changes in help output can break tests without functional regressions.
  - **Feature variance:** Option list differences across builds (e.g., SELinux enabled/disabled) can cause false failures.
  - **Locale sensitivity:** Non-C locale output would invalidate this fixture if environment is not normalized.

- **Study notes**
  - This fixture confirms semantic rule: `--non-unique` is meaningful only when setting a UID via `--uid`.
  - Useful reference for expected UX consistency: emit targeted error first, then usage summary/options.
  - If updating `usermod` options/help, this file likely requires synchronized fixture refresh.

