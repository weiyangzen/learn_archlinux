# Research: sources/base-system/bash/parse.y

## Purpose
`parse.y` is Bash's core grammar and lexer implementation (Bison/Yacc source) for shell command parsing. It defines token classes, grammar productions, command AST construction hooks, and major parser-side runtime behavior (prompting, here-doc collection, alias-aware input stacking, command substitution reparse flows, and syntax error reporting).

## Important symbols/config
- Grammar entrypoint: `%start inputunit`.
- Token families: reserved words (`IF`, `FOR`, `CASE`, ...), word tokens (`WORD`, `ASSIGNMENT_WORD`, `REDIR_WORD`), redirection operators, special synthetic tokens (`DOLPAREN`, `DOLBRACE`, `yacc_EOF`).
- Parser globals:
  - `parser_state` bitmask (tracks modes like command substitution, heredoc, regexp, alias handling).
  - `current_token`, `last_read_token`, `token_to_read` token flow controls.
  - `need_here_doc` + `redir_stack[]` deferred here-doc processing.
  - `shell_eof_token` for nested parser contexts (`$(...)`, `${ ...; }`).
- Grammar->AST glue calls: `make_simple_command`, `command_connect`, `make_for_command`, `make_if_command`, `make_case_command`, `make_function_def`, `make_redirection`, etc.
- Input sources are abstracted through `BASH_INPUT` and switched via `with_input_from_stream/string/stdin`, with push/pop stacks for nested parse sessions.
- Complex lexical helpers:
  - `read_token`, `read_token_word`, `special_case_tokens`, `CHECK_FOR_RESERVED_WORD`.
  - Recursive grouped parsing: `parse_matched_pair`, `parse_comsub`, `parse_dparen`, `parse_arith_cmd`, `parse_string_to_command`.
- Prompt decoding and expansion: `decode_prompt_string` handles PS1/PS2/PS0 escape sequences and optional prompt expansion via `expand_prompt_string`.

## Dependencies
- Internal headers: `shell.h`, `parser.h`, `execute_cmd.h`, `trap.h`, `flags.h`, `mailcheck.h`, `test.h`, `builtins/*`, `input`/buffered stream support, mb/locale utilities.
- Optional feature gates via compile-time macros: `READLINE`, `HISTORY`, `JOB_CONTROL`, `ALIAS`, `COND_COMMAND`, `ARRAY_VARS`, `DPAREN_ARITHMETIC`, `EXTENDED_GLOB`, `TRANSLATABLE_STRINGS`, `PROMPT_STRING_DECODE`, `HANDLE_MULTIBYTE`.
- Uses parser runtime state structs from other modules (`sh_parser_state_t`, `sh_input_line_state_t`) and command/word/redirect structs.

## Integration role
- This file is the central parse front-end for Bash execution.
- It converts text input into command structures consumed by execution layers.
- It mediates parser behavior consistency across:
  - interactive input (prompting/history),
  - scripts/streams,
  - recursive parsing (`eval`, command substitution, compound assignment parsing).
- `parser.h` exports many state bits and globals defined/managed here.

## Risks
- High complexity and global mutable state create regression risk when changing token logic or parser flags.
- Alias expansion + nested input stacks (`push_string`/`pop_string`) are delicate and can create recursion/order bugs.
- Here-doc deferral (`need_here_doc`) and command substitution reparsing must stay synchronized with token/error state.
- Multibyte handling (`shell_input_line_property`) can silently desync lexical position assumptions.
- Error-path and reset behavior (`reset_parser`, `report_syntax_error`) must preserve top-level control flow semantics.

## Study notes
- Best reading order for contributors:
  1. grammar rules (`inputunit` through pipeline/list productions),
  2. `read_token`/`read_token_word`,
  3. `parse_matched_pair` + `parse_comsub`,
  4. parser save/restore APIs.
- State machine understanding is critical; map each `PST_*` bit to where it is set/cleared.
- `parse.y` is not only grammar; it embeds significant lexer/input/prompt/history logic.
