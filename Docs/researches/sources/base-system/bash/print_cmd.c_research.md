# Research: sources/base-system/bash/print_cmd.c

## Purpose
Converts parsed command ASTs to printable shell text and supports tracing output (`set -x`) formatting.

## Important symbols/config
- Printer buffer state: `the_printed_command`, `the_printed_command_size`, `command_string_index`.
- Formatting state: `indentation`, `indentation_amount`, `inside_function_def`, `printing_connection`, `printing_comsub`, `deferred_heredocs`.
- Public interfaces:
  - `make_command_string`, `print_command`, `print_comsub`
  - `named_function_string`
  - xtrace APIs: `xtrace_set`, `xtrace_init`, `xtrace_reset`, `xtrace_print_word_list`, `xtrace_print_assignment`, `xtrace_print_cond_term`, `xtrace_print_arith_cmd`
- Core internals: `make_command_string_internal`, `print_redirection_list`, heredoc header/body deferral, `cprintf` buffer builder.

## Dependencies
- AST/types from `shell.h` and parser token defs (`y.tab.h`).
- Readline/PS4 prompt decoding for xtrace prefix (`indirection_level_string`).
- Redirection types from command structures (`REDIRECT`, instruction enums).

## Integration role
- Used for user-facing pretty printing, debug views, and function-definition serialization.
- Supplies trace formatting path used during command execution diagnostics.

## Risks
- Global mutable formatting state makes printer non-reentrant.
- Heredoc deferral ordering is subtle and tightly coupled to parser semantics.
- `cprintf` supports limited format specifiers by design; misuse can trigger programming errors.

## Study notes
- Connection printing is left-heavy-aware and defers heredoc bodies until connector emission.
- POSIX vs Bash function formatting differences are handled in `print_function_def`/`named_function_string`.
