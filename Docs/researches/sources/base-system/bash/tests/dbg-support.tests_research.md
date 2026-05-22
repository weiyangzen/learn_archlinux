# Research: sources/base-system/bash/tests/dbg-support.tests

- Purpose: Primary test driver script for the dbg-support scenario set in the Bash test harness.
- Important symbols/config: shebang: none; functions: fn1,fn2 fn3,fn4 print_debug_trap,print_return_trap; uppercase vars: none prominent; shell toggles: shopt -s extdebug ; set flags: set -o,set -o,set -T,set -o.
- Dependencies: references: dbg-support.sub,dbg-support.tests dbg-support3.sub; invoked utilities: echo,trap.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dbg-support.right,dbg-support.sub dbg-support.tests,dbg-support2.right dbg-support2.tests,dbg-support3.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 152 lines, 3316 bytes, type c program text, ASCII text. Focus on DEBUG trap, extdebug, and call-stack metadata expectations during debugging flows.
