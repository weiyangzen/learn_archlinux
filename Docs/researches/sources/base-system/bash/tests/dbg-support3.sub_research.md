# Research: sources/base-system/bash/tests/dbg-support3.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: callstack; uppercase vars: none prominent; shell toggles: shopt -s extdebug ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dbg-support3.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 52 lines, 1142 bytes, type ASCII text. Focus on DEBUG trap, extdebug, and call-stack metadata expectations during debugging flows.
