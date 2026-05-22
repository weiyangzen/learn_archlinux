# Research: sources/base-system/bash/tests/func.tests

- Purpose: Primary test driver script for the func scenario set in the Bash test harness.
- Important symbols/config: shebang: none; functions: myfunction; uppercase vars: AVAR,FUNCNAME; shell toggles: none detected; set flags: set -f,set -f,set -f,set -f,set -f,set -f,set -f.
- Dependencies: references: func1.sub,func2.sub func3.sub,func4.sub func5.sub; invoked utilities: cat,echo exit,export sleep,test type,unset wait.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: func.right,func.tests func1.sub,func2.sub func3.sub,func4.sub func5.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 213 lines, 2854 bytes, type ASCII text. Review function scope, return status, and redefinition visibility behavior.
