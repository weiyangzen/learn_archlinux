# Research: sources/base-system/bash/lib/readline/doc/rlman.fns

- Purpose: Sorted function/command/variable index for Readline manual.
- Important symbols/config:
  - Alphabetized `\initial` buckets including command keybindings and `rl_*` APIs.
  - Normalizes names into printable code-format index entries.
- Dependencies: Sorted output from `rlman.fn`.
- Integration role: Drives final “Function and Variable Index” appendix for readers.
- Risks:
  - Sorting and page references are build-dependent and may drift across toolchain versions.
- Study notes: High-value quick reference when auditing API surface or checking whether a symbol is documented.
