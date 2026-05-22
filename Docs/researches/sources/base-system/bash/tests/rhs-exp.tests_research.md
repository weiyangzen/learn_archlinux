# Research: sources/base-system/bash/tests/rhs-exp.tests

- Purpose: Primary test driver script defining and sequencing assertions for this suite.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: selvecs, var
  - Shell option lines: None obvious
  - Key builtins seen: echo
- Dependencies:
  - Referenced local test artifacts: rhs-exp1.sub
  - External command usage hints: echo
- Integration role:
  - Owns suite orchestration and calls subordinate `.sub` scripts plus `.right` expectations.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Read top-to-bottom to map scenario order, then open each referenced `.sub` file.
  - File stats: 2792 bytes, 64 lines.
