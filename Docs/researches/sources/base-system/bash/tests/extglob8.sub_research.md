# Research: sources/base-system/bash/tests/extglob8.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: BASH_COMPAT; shell toggles: shopt -u extglob; shopt -u extglob; shopt -u extglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob8.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 33 lines, 1032 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
