# Research: sources/base-system/bash/command.h

## Purpose
Defines Bash internal AST/data model for parsed commands, redirections, words, and execution flags, plus copy-function declarations.

## Important symbols/config
- Redirection model:
  - `enum r_instruction` for all redirection operators.
  - `REDIRECT`, `REDIRECTEE`, redirection error codes (`AMBIGUOUS_REDIRECT`, `NOCLOBBER_REDIRECT`, etc.).
  - helper macros: `OUTPUT_REDIRECT`, `INPUT_REDIRECT`, `WRITE_REDIRECT`, `TRANSLATE_REDIRECT`, etc.
- Word model:
  - `WORD_DESC`, `WORD_LIST`.
  - rich `W_*` flags controlling expansion/splitting/assignment semantics.
  - `PF_*` parameter-expansion flag constants.
- Command model:
  - `enum command_type` and main `COMMAND` union container.
  - specific node structs: `SIMPLE_COM`, `FOR_COM`, `CASE_COM`, `IF_COM`, `WHILE_COM`, `FUNCTION_DEF`, `SUBSHELL_COM`, `CONNECTION`, `COPROC_COM`, optional `SELECT_COM`, `ARITH_COM`, `ARITH_FOR_COM`, `COND_COM`.
  - command execution flags `CMD_*`.
- Subshell/coproc state flags:
  - `SUBSHELL_*`, `COPROC_*`; external `Coproc sh_coproc`.
- Copy API declarations from `copy_cmd.c`:
  - `copy_command`, `copy_word`, `copy_word_list`, etc.

## Dependencies
- Includes `stdc.h`; many feature-specific structs gated by compile-time macros (`SELECT_COMMAND`, `DPAREN_ARITHMETIC`, `COND_COMMAND`, `ARITH_FOR_COMMAND`).

## Integration role
- Foundational schema shared by parser, expander, executor, debugger, and copier logic.
- Encodes both syntax tree shape and execution policy flags in one contract.

## Risks
- Very high coupling surface: changing struct fields/flags has cross-subsystem impact.
- Many bit flags have subtle interactions (e.g., expansion suppression + assignment contexts).
- Optional compile-time nodes alter layout/available unions, requiring consistent macro configuration across units.

## Study notes
- Treat this as the canonical schema reference when navigating parse/exec code.
- Useful first pass: understand `COMMAND`, `REDIRECT`, `WORD_DESC`, then the `CMD_*` and `W_*` flag spaces.
