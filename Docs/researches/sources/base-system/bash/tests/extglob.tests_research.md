# Research: sources/base-system/bash/tests/extglob.tests

- Purpose: Primary test driver script for the extglob scenario set in the Bash test harness.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: LC_COLLATE,MYDIR TEST,TESTDIR; shell toggles: shopt -s extglob; shopt -s globstar; shopt -u globstar ; set flags: none explicit.
- Dependencies: references: extglob1.sub,extglob1a.sub extglob3.sub,extglob4.sub extglob5.sub,extglob6.sub extglob7.sub,extglob8.sub; invoked utilities: echo,exit rm,test touch,unset.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob.right,extglob.tests extglob1.sub,extglob1a.sub extglob2.right,extglob2.sub extglob2.tests,extglob3.right extglob3.sub,extglob3.tests extglob4.sub,extglob5.sub extglob6.sub,extglob7.sub extglob8.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 396 lines, 6687 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
