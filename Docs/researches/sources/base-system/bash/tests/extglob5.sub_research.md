# Research: sources/base-system/bash/tests/extglob5.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: GLOBIGNORE,TESTDIR; shell toggles: shopt -s extglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,exit rm,touch.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob5.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 31 lines, 983 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
