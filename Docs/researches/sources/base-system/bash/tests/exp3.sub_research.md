# Research: sources/base-system/bash/tests/exp3.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: IFS; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,read.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: exp3.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 7 lines, 186 bytes, type ASCII text. Cover arithmetic, parameter, and brace expansion precedence with side effects.
