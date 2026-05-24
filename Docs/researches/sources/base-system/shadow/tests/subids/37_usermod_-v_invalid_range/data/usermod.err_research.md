# Research: sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/data/usermod.err

Source group: `group-007125-adea06a7deb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/data/usermod.err`

- **Purpose**
  - Golden stderr fixture for a `shadow` test case that verifies `usermod -v` rejects an invalid subordinate UID range where start > end.

- **Important symbols / configuration**
  - Exact expected diagnostic text:
    - `usermod: invalid subordinate uid range '110000-100000'`
  - Embedded range literal `110000-100000` encodes the failing condition (descending interval).

- **Dependencies**
  - Produced by `usermod` (from `shadow`), specifically subordinate ID range parsing/validation.
  - Test harness likely compares stderr output byte-for-byte against this file.
  - Implicit dependency on stable locale/messages (typically `C` locale in tests).

- **Integration role**
  - Acts as assertion data for negative-path validation in the `subids` test suite.
  - Confirms user-facing error handling for malformed `-v` input.

- **Risks**
  - **Brittleness**: any wording/punctuation change in `usermod` error strings will fail the test even if behavior is still correct.
  - **Localization sensitivity**: non-`C` locale could alter output and cause false failures.
  - **Formatting coupling**: quoting style around range is part of expected output.

- **Study notes**
  - This fixture implies parser semantics require monotonic ranges (`start <= end`).
  - Useful anchor when tracing where `usermod` validates subordinate UID intervals and emits diagnostics.

