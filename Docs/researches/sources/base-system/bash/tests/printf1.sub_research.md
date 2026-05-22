# Research: sources/base-system/bash/tests/printf1.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: None obvious
  - Variable assignments: LC_ALL, LC_NUMERIC, Z1, Z2, format
  - Shell option lines: None obvious
  - Key builtins seen: unset, printf, echo, test, cd
- Dependencies:
  - Referenced local test artifacts: None obvious
  - External command usage hints: printf, cut, echo, test
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Behavior can vary with POSIX mode, shell options, and version-specific Bash patches.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 8688 bytes, 352 lines.
