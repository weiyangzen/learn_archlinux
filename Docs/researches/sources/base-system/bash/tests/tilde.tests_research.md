# Research: sources/base-system/bash/tests/tilde.tests

- Purpose: Primary test driver script defining and sequencing assertions for this suite.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: wdir, HOME, SHELL, path, XPATH, PPATH, USER
  - Shell option lines: set +o posix, set -o posix
  - Key builtins seen: command, export, test, set, echo, cd, declare, printf, unset, exit
- Dependencies:
  - Referenced local test artifacts: tilde3.sub
  - External command usage hints: test, echo, printf
- Integration role:
  - Owns suite orchestration and calls subordinate `.sub` scripts plus `.right` expectations.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Behavior can vary with POSIX mode, shell options, and version-specific Bash patches.
- Study notes:
  - Read top-to-bottom to map scenario order, then open each referenced `.sub` file.
  - File stats: 2068 bytes, 95 lines.
