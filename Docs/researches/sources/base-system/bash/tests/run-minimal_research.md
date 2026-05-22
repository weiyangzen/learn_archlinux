# Research: sources/base-system/bash/tests/run-minimal

- Purpose: Runner wrapper that invokes bash test harness for a specific feature suite.
- Important symbols/config:
  - Shebang: #! /bin/sh
  - Functions: None obvious
  - Variable assignments: SUFFIX, BASH_TSTOUT, PATH
  - Shell option lines: set +o posix
  - Key builtins seen: export, echo, trap, unset, set, readonly, typeset, test, exit
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: echo, rm, test
- Integration role:
  - Entry point invoked directly by developers/CI to run one suite via the shared harness.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Behavior can vary with POSIX mode, shell options, and version-specific Bash patches.
- Study notes:
  - Start here when learning suite execution flow; inspect called `.tests` script next.
  - File stats: 2388 bytes, 80 lines.
