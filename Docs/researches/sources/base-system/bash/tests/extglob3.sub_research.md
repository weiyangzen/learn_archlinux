# Research: sources/base-system/bash/tests/extglob3.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: DIR; shell toggles: shopt -s extglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,rm touch.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob3.right,extglob3.sub extglob3.tests.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 37 lines, 918 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
