# Research: sources/base-system/bash/tests/rhs-exp.right

- Purpose: Golden expected-output fixture consumed by harness diff/compare checks.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: None obvious
  - Key builtins seen: None obvious
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: None obvious
- Integration role:
  - Acts as the canonical stdout/stderr comparison target for regression detection.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Golden output is brittle to intentional message-format changes and locale differences.
- Study notes:
  - Use with `diff -u` against runtime output to understand expected semantics.
  - File stats: 2430 bytes, 105 lines.
