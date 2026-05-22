# Research: sources/base-system/bash/tests/rsh.right

- Purpose: Golden expected-output fixture consumed by harness diff/compare checks.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: None obvious
  - Key builtins seen: command, hash, cd, readonly, source, set, exec
- Dependencies:
  - Referenced local test artifacts: rsh1.sub, rsh2.sub, rsh.tests
  - External command usage hints: cat
- Integration role:
  - Acts as the canonical stdout/stderr comparison target for regression detection.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Golden output is brittle to intentional message-format changes and locale differences.
- Study notes:
  - Use with `diff -u` against runtime output to understand expected semantics.
  - File stats: 1025 bytes, 20 lines.
