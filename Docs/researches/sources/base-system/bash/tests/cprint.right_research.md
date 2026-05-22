# Research: sources/base-system/bash/tests/cprint.right

- Purpose: Golden expected-output snapshot used to validate cprint execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: cprint.tests; invoked utilities: cat,echo eval,exit false,test true,type.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: cprint.right,cprint.tests.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 72 lines, 1399 bytes, type ASCII text. Review escape and format handling plus locale-sensitive printing behavior.
