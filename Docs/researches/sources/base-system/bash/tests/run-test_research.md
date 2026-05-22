# Research: sources/base-system/bash/tests/run-test

- Purpose: Runner wrapper that invokes bash test harness for a specific feature suite.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: None obvious
  - Key builtins seen: unset, test
- Dependencies:
  - Referenced local test artifacts: test.tests, test.right
  - External command usage hints: test, diff, rm
- Integration role:
  - Entry point invoked directly by developers/CI to run one suite via the shared harness.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Start here when learning suite execution flow; inspect called `.tests` script next.
  - File stats: 130 bytes, 4 lines.
