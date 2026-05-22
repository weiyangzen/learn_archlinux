# Research: sources/base-system/bash/tests/extglob2.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: LANG; shell toggles: shopt -s extglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,exit.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob2.right,extglob2.sub extglob2.tests.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 31 lines, 378 bytes, type Unicode text, UTF-8 text. Verify extglob enablement boundaries and pattern-matching edge cases.
