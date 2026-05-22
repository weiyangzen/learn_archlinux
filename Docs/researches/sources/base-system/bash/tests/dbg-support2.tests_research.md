# Research: sources/base-system/bash/tests/dbg-support2.tests

- Purpose: Primary test driver script for the dbg-support2 scenario set in the Bash test harness.
- Important symbols/config: shebang: none; functions: print_trap; uppercase vars: none prominent; shell toggles: shopt -s extdebug ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,trap.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dbg-support2.right,dbg-support2.tests.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 33 lines, 982 bytes, type ASCII text. Focus on DEBUG trap, extdebug, and call-stack metadata expectations during debugging flows.
