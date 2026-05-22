# Research: sources/base-system/bash/tests/run-procsub

- Purpose: Runner wrapper that invokes bash test harness for a specific feature suite.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: None obvious
  - Key builtins seen: echo
- Dependencies:
  - Referenced local test artifacts: procsub.tests, procsub.right
  - External command usage hints: echo, diff, rm
- Integration role:
  - Entry point invoked directly by developers/CI to run one suite via the shared harness.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Start here when learning suite execution flow; inspect called `.tests` script next.
  - File stats: 380 bytes, 7 lines.
