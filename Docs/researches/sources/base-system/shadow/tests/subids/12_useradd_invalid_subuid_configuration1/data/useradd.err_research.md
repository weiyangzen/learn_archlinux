# Research: sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/data/useradd.err

Source group: `group-007025-5fdbf378569a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/data/useradd.err`

- **Purpose**: Golden stderr fixture for a `shadow` test case validating `useradd` behavior when subordinate UID config is invalid.
- **Important symbols/configuration**:
  - `SUB_UID_MIN=600100000`
  - `SUB_UID_MAX=100000`
  - `SUB_UID_COUNT=10000`
  - Error indicates these three are jointly inconsistent (min is above max, making allocation impossible).
- **Dependencies**:
  - `useradd` subordinate-ID allocation logic.
  - Subuid-related configuration source (typically `login.defs`-driven values in test setup).
  - Test harness that compares actual stderr to this expected output.
- **Integration role**:
  - Confirms the command fails fast with a specific diagnostic:
    1. invalid config triplet report
    2. follow-up failure: “can't create subordinate user IDs”.
  - Guards regression in config validation and error messaging path.
- **Risks**:
  - **Brittle output matching**: exact text/punctuation changes can fail tests without behavioral regressions.
  - **Localization sensitivity**: non-English locales could break expected stderr matching if locale is not pinned.
  - **Numeric-format coupling**: any formatting change (spacing, commas) may invalidate fixture.
- **Study notes**:
  - This case demonstrates cross-field validation, not single-parameter validation.
  - Expected failure path is specifically subordinate UID creation, useful for tracing where validation is enforced in `useradd`.

