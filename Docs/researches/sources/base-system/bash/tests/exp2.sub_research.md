# Research: sources/base-system/bash/tests/exp2.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: A,K; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,eval unset.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: exp2.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 12 lines, 269 bytes, type ASCII text. Cover arithmetic, parameter, and brace expansion precedence with side effects.
