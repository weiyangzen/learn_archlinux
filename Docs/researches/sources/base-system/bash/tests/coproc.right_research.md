# Research: sources/base-system/bash/tests/coproc.right

- Purpose: Golden expected-output snapshot used to validate coproc execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: coproc.tests; invoked utilities: primarily shell builtins and grammar.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: coproc.right,coproc.tests.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 10 lines, 84 bytes, type ASCII text. Validate job-control and coprocess timing with file-descriptor handling; output can be race-sensitive across platforms.
