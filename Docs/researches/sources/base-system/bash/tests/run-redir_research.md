# Research: sources/base-system/bash/tests/run-redir

- Purpose: Runner wrapper that invokes bash test harness for a specific feature suite.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: None obvious
  - Shell option lines: None obvious
  - Key builtins seen: echo, test
- Dependencies:
  - Referenced local test artifacts: redir.tests, redir.right
  - External command usage hints: echo, diff, test, rm
- Integration role:
  - Entry point invoked directly by developers/CI to run one suite via the shared harness.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Redirection tests depend on clean filesystem state and predictable file descriptors.
- Study notes:
  - Start here when learning suite execution flow; inspect called `.tests` script next.
  - File stats: 465 bytes, 7 lines.
