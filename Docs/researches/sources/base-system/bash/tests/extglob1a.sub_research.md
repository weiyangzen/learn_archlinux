# Research: sources/base-system/bash/tests/extglob1a.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: TESTDIR; shell toggles: shopt -s extglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,exit rm,test touch.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob1a.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 29 lines, 906 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
