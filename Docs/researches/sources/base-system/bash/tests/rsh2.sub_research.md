# Research: sources/base-system/bash/tests/rsh2.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: PATH
  - Shell option lines: set -r
  - Key builtins seen: cd, local, hash, set, echo, exit
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: cp, rm, echo
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 823 bytes, 30 lines.
