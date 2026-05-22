# Research: sources/base-system/bash/lib/readline/doc/hsuser.texi

- Purpose: User-facing history expansion syntax and behavior guide (with optional Bash-specific sections under conditionals).
- Important symbols/config:
  - Core syntax sections: event designators, word designators, and modifiers (`s/old/new/`, `g`, `G`, `p`, etc.).
  - Conditional Bash content (`@ifset BashFeatures`) documents shell history builtins (`fc`, `history`) and env vars (`HISTFILE`, `HISTSIZE`, `HISTTIMEFORMAT`, etc.).
  - Explains quoting rules and expansion-inhibition behavior.
- Dependencies: Included by `history.texi`; shared conceptual linkage with Bash manual behavior.
- Integration role: Defines interactive history UX expectations that the History/Readline stack and Bash expose.
- Risks:
  - Conditional sections can diverge from real Bash behavior if not synchronized with shell implementation.
  - Complex quoting and modifier rules are easy to misread by users and maintainers.
- Study notes: This file is primarily semantics and user mental model; function-level API details are intentionally delegated to `hstech.texi`.
