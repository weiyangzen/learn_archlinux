# Research: sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/data/usermod.err

Source group: `group-008060-36284f697e93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/data/usermod.err`

- **Purpose**: Golden stderr fixture for a negative `usermod` test case (`12_usermod_usage_bad-f`). It captures expected CLI error text when an invalid numeric value is passed.
- **Important symbols/configuration**:  
  - Exact expected message: `usermod: invalid numeric argument 'bar'`  
  - The quoted token `'bar'` indicates the bad user input being validated by the test.
- **Dependencies**: Consumed by the test harness comparing actual `usermod` stderr output against this file (likely exact or near-exact string match).
- **Integration role**: Acts as an assertion artifact ensuring argument parsing/validation in `usermod` rejects non-numeric input for a numeric option and reports a stable diagnostic.
- **Risks**:  
  - **Brittle matching** if upstream changes punctuation/wording/localization.  
  - Locale/environment differences could break tests if stderr is not forced to `C` locale.
- **Study notes**:  
  - Review companion test script/input in the same test directory to identify which `-f`/numeric option is under test.  
  - If failures appear after upstream updates, evaluate whether tests should assert full string vs pattern/substring for better resilience.

