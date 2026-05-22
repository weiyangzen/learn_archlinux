# Research: sources/base-system/bash/tests/extglob4.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: GTDIR,LANG LC_ALL; shell toggles: shopt -s extglob; shopt -s dotglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,exit rm,touch.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob4.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 45 lines, 1196 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
