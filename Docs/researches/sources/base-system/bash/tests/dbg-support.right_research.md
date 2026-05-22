# Research: sources/base-system/bash/tests/dbg-support.right

- Purpose: Golden expected-output snapshot used to validate dbg-support execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: dbg-support.sub,dbg-support.tests dbg-support3.sub; invoked utilities: primarily shell builtins and grammar.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dbg-support.right,dbg-support.sub dbg-support.tests,dbg-support2.right dbg-support2.tests,dbg-support3.sub.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 374 lines, 10925 bytes, type ASCII text. Focus on DEBUG trap, extdebug, and call-stack metadata expectations during debugging flows.
