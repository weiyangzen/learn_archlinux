# Research: sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/data/usermod.err

Source group: `group-007137-beb9f72289f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/data/usermod.err`

- **Purpose**
  - Expected stderr fixture for a negative test of `usermod` in the `subids` test suite.
  - Captures the exact failure message when an invalid subordinate GID range is provided.

- **Important symbols / configuration**
  - Error text: `usermod: invalid subordinate gid range '100000-110000a'`
  - Invalid token is the range suffix `a`, implying the parser expects a strictly numeric `start-end` format.

- **Dependencies**
  - Depends on `usermod` error-message behavior (from `shadow` tools).
  - Likely consumed by a harness that compares command stderr against this fixture (exact/near-exact string matching).

- **Integration role**
  - Acts as a regression guard for CLI input validation in subordinate ID range handling.
  - Ensures malformed `-W`/subgid range input is rejected with a deterministic diagnostic.

- **Risks**
  - **Brittleness risk:** wording/punctuation changes in upstream error strings can fail tests without functional regressions.
  - **Locale risk:** if tests run under non-C locale, message text may differ and break matching.
  - **Coverage limit:** this fixture only demonstrates one malformed pattern (`trailing alpha`), not broader invalid formats.

- **Study notes**
  - This file is output-only evidence; semantics of `-W` and parser rules must be confirmed from neighboring test driver files or `usermod` source.
  - Useful anchor for identifying where subordinate range parsing emits diagnostics in code.

