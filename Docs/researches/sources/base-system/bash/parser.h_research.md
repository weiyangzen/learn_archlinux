# Research: sources/base-system/bash/parser.h

## Purpose
`parser.h` is the public parser-state header for Bash internals. It publishes parser mode bit flags, delimiter-stack structure, shared `${...}` scanning constants, parser-related globals, and selected externs used by other modules.

## Important symbols/config
- Parser-state bitmask constants (`PST_*`), including key active flags:
  - `PST_CASEPAT`, `PST_ALEXPNEXT`, `PST_SUBSHELL`, `PST_CMDSUBST`, `PST_CONDCMD`, `PST_CONDEXPR`, `PST_EXTPAT`, `PST_COMPASSIGN`, `PST_EOFTOKEN`, `PST_REGEXP`, `PST_HEREDOC`, `PST_REDIRLIST`, `PST_NOEXPAND`, `PST_NOERROR`, `PST_STRING`, `PST_CMDBLTIN`, `PST_FUNSUBST`.
  - Also documents several currently unused bits (`PST_NEEDCLOSBRC`, `PST_DBLPAREN`, `PST_ARITHFOR`, `PST_ALEXPAND`, `PST_FORCMD`).
- `struct dstack`: delimiter stack used by parser/history logic.
- `${...}` lexical state constants: `DOLBRACE_PARAM`, `DOLBRACE_OP`, `DOLBRACE_WORD`, `DOLBRACE_QUOTE`, `DOLBRACE_QUOTE2`.
- `FUNSUB_CHAR(n)` macro controls valid chars after `${` that indicate foreground command substitution path.
- Extern parser globals (`parser_state`, `current_token`, `line_number`, prompts, EOF behavior counters, heredoc flags).

## Dependencies
- Includes `command.h` and `input.h` for shared parser/executor/input types.
- Consumed by parser implementation (`parse.y`) and other components needing parser state awareness (e.g., history/expansion paths).

## Integration role
- Defines the parser state ABI inside Bash.
- Provides canonical bit meanings so non-parser modules can coordinate behavior with parse context.

## Risks
- Changes to `PST_*` values or semantics can cascade widely across parser, history, expansion, and execution subsystems.
- Unused flags can confuse maintainers if repurposed without full audit.
- Macros like `FUNSUB_CHAR` directly affect parsing acceptance and must align with parser implementation assumptions.

## Study notes
- This header is the quickest map of parser modes before diving into `parse.y`.
- When debugging context-sensitive parsing bugs, trace `parser_state` transitions against these constants.
