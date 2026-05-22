# Research: sources/base-system/bash/tests/dstack.right

- Purpose: Golden expected-output snapshot used to validate dstack execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: dstack.tests; invoked utilities: primarily shell builtins and grammar.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dstack.right,dstack.tests dstack2.right,dstack2.tests.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 55 lines, 1287 bytes, type ASCII text. Inspect directory-stack pushd and popd semantics with stack-print ordering.
