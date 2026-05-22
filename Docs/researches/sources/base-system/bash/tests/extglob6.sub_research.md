# Research: sources/base-system/bash/tests/extglob6.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: none declared; uppercase vars: DIR,LC_COLLATE; shell toggles: shopt -s dotglob; shopt -u dotglob ; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,rm sort,touch.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: extglob6.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 43 lines, 1000 bytes, type ASCII text. Verify extglob enablement boundaries and pattern-matching edge cases.
