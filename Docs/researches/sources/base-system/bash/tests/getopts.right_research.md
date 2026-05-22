# Research: sources/base-system/bash/tests/getopts.right

- Purpose: Golden expected-output snapshot used to validate getopts execution results.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: OPTERR,OPTIND RO; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: getopts.tests,getopts1.sub getopts10.sub,getopts4.sub getopts5.sub,getopts7.sub; invoked utilities: unset.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: getopts.right,getopts.tests getopts1.sub,getopts10.sub getopts2.sub,getopts3.sub getopts4.sub,getopts5.sub getopts6.sub,getopts7.sub getopts8.sub,getopts9.sub.
- Risks: Whitespace, locale, or tracing-format drift can create noisy diffs unrelated to semantic regressions.
- Study notes: File stats: 70 lines, 1610 bytes, type ASCII text. Check OPTIND resets, error modes, and option-argument parsing corner cases.
