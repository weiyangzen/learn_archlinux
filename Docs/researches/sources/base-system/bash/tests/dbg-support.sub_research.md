# Research: sources/base-system/bash/tests/dbg-support.sub

- Purpose: Auxiliary subtest script fragment invoked or sourced by related test drivers.
- Important symbols/config: shebang: none; functions: sourced_fn; uppercase vars: none prominent; shell toggles: none detected; set flags: none explicit.
- Dependencies: references: none explicit; invoked utilities: echo,eval test.
- Integration role: Located under sources/base-system/bash/tests and participates with sibling artifacts: dbg-support.right,dbg-support.sub dbg-support.tests,dbg-support2.right dbg-support2.tests,dbg-support3.sub.
- Risks: Behavior is sensitive to Bash version, shell options, and environment state; brittle assumptions can mask real regressions.
- Study notes: File stats: 39 lines, 1317 bytes, type ASCII text. Focus on DEBUG trap, extdebug, and call-stack metadata expectations during debugging flows.
