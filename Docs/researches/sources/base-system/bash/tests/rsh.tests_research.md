# Research: sources/base-system/bash/tests/rsh.tests

- Purpose: Primary test driver script defining and sequencing assertions for this suite.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: PATH, SHELL
  - Shell option lines: set -r, set +r, set +o restricted
  - Key builtins seen: test, enable, set, cd, local, echo, source, command, exec
- Dependencies:
  - Referenced local test artifacts: rsh1.sub, rsh2.sub
  - External command usage hints: test, echo, cat, rm, date
- Integration role:
  - Owns suite orchestration and calls subordinate `.sub` scripts plus `.right` expectations.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Read top-to-bottom to map scenario order, then open each referenced `.sub` file.
  - File stats: 1281 bytes, 50 lines.
