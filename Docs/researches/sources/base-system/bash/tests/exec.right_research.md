# Research: sources/base-system/bash/tests/exec.right

- Purpose: Golden expected-output snapshot used to validate exec execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: exec1.sub,exec17.sub exec3.sub,exec5.sub; invoked utilities: cat,echo exec,exit test,trap unset.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: exec.right,exec1.sub exec10.sub,exec11.sub exec12.sub,exec13.sub exec14.sub,exec15.sub exec16.sub,exec17.sub exec2.sub,exec3.sub exec4.sub,exec5.sub exec6.sub,exec7.sub exec8.sub,exec9.sub execscript.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 271 lines, 3970 bytes, type ASCII text. Examine exec replacement, redirection inheritance, and exit-status propagation edge cases.
