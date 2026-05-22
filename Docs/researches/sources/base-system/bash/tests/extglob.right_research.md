# Research: sources/base-system/bash/tests/extglob.right

- Purpose: Golden expected-output snapshot used to validate extglob execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: primarily shell builtins and grammar.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob.right,extglob.tests extglob1.sub,extglob1a.sub extglob2.right,extglob2.sub extglob2.tests,extglob3.right extglob3.sub,extglob3.tests extglob4.sub,extglob5.sub extglob6.sub,extglob7.sub extglob8.sub.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 191 lines, 1661 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
