# Research: sources/base-system/bash/tests/shopt1.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: t1, t2, S1, S2
  - Shell option lines: shopt -u $o;
  - Key builtins seen: shopt, echo, compgen
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: mktemp, touch, echo, diff, rm
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Low direct risk; main concern is silent drift from harness conventions.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 1214 bytes, 52 lines.
