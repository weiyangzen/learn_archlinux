# Research: sources/base-system/bash/tests/exec17.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: FN,PATH; shell toggles: shopt -s execfail ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,exec exit,export rm,test.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: exec17.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 69 lines, 2151 bytes, type ASCII text. Examine exec replacement, redirection inheritance, and exit-status propagation edge cases.
