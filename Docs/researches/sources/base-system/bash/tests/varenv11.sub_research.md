# Research: sources/base-system/bash/tests/varenv11.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: func, func2
  - Variable assignments: foo, bar, a
  - Shell option lines: None obvious
  - Key builtins seen: local, readonly, declare, help, unset
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: None obvious
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 964 bytes, 43 lines.
