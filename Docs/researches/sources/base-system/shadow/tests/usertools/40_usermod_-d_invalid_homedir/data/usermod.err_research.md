# Research: sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/data/usermod.err

Source group: `group-007469-2e52ddcf36a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/data/usermod.err`

- **Purpose**: Golden stderr fixture for a `usermod` negative test (`-d` invalid home directory case). It captures the exact error text expected from the tool.
- **Important symbols/configuration**:
  - Literal expected message:
    - `usermod: invalid field 'home`
    - `directory'`
  - The split across two lines is significant; test logic may assert byte/line-exact output.
- **Dependencies**:
  - Consumed by the surrounding test case under `tests/usertools/40_usermod_-d_invalid_homedir`.
  - Implicitly depends on `usermod` emitting stable stderr wording for this validation path.
- **Integration role**:
  - Acts as an oracle file compared against runtime stderr during test execution.
  - Helps verify input parsing/validation behavior for invalid home-directory-related input.
- **Risks**:
  - Fragile to upstream message wording, punctuation, localization, or line-wrap changes.
  - If locale is not fixed (e.g., `C` locale), this fixture can fail on translated environments.
- **Study notes**:
  - Confirm where comparison is done (exact diff vs regex/normalized output).
  - Check whether newline splitting is intentional from parser behavior or terminal formatting.
  - Review sibling fixtures in nearby tests to infer expected stderr stability conventions.

