# Research: sources/base-system/bash/tests/unicode1.sub

- Purpose: Sub-test fragment sourced or executed by parent test scripts to isolate scenarios.
- Important symbols/config:
  - Shebang: None
  - Functions: localewarn
  - Variable assignments: ErrorCnt, TestCnt, EChar, LC_CTYPE, fr_FR_ISO_8859_1, zh_TW_BIG5, jp_JP_SHIFT_JIS, C_UTF_8
  - Shell option lines: None obvious
  - Key builtins seen: unset, echo, local, let, printf
- Dependencies:
  - Referenced local test artifacts: unicode1.sub
  - External command usage hints: echo, printf, grep
- Integration role:
  - Implements scenario-level checks reused by parent `.tests` files.
  - Directory context: `sources/base-system/bash/tests` GNU Bash regression harness.
- Risks:
  - Behavior can vary with POSIX mode, shell options, and version-specific Bash patches.
- Study notes:
  - Correlate assertions with parent `.tests` and matching `.right` fixture outputs.
  - File stats: 47470 bytes, 608 lines.
