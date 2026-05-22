# Research: sources/base-system/bash/make_cmd.c

## Purpose
Constructs parser AST nodes and related objects (`COMMAND`, `WORD_DESC`, `WORD_LIST`, redirects, here-doc content) during parse-time assembly.

## Important symbols and configuration
- Object-cache setup: `cmd_init`, `wdcache`, `wlcache` (`ocache_*` usage).
- Word constructors:
  - `alloc_word_desc`, `make_bare_word`, `make_word_flags`, `make_word`, `make_word_from_token`, `make_word_list`.
- Command node constructors for grammar productions:
  - control flow (`make_for_command`, `make_if_command`, `make_while_command`, etc.)
  - expression forms (`make_arith_command`, `make_arith_for_command`, `make_cond_command`)
  - compound forms (`make_group_command`, `make_subshell_command`, `make_coproc_command`, `make_function_def`).
- Redirection and here-doc parsing:
  - `make_redirection` sets open/move/dup semantics and flags.
  - `make_here_document` reads body immediately, handles delimiter quoting and `<<-` tab stripping.
- List/grammar normalization:
  - `clean_simple_command` reverses words/redirects to source order.
  - `connect_async_list` fixes parser precedence artifact for trailing `&` on `;` lists.

## Dependencies
- Parser globals (`parser_state`, `line_number`), execution constants/flags, expansion helpers (`string_quote_removal`, `read_secondary_line`), command/word disposal utilities.

## Integration role
Critical bridge from lexer/yacc reductions to executable command graph consumed by execution engine.

## Risks and study notes
- Here-doc handling has subtle POSIX quoting rules and backward-compatibility branches.
- Many compile-time feature paths (`COND_COMMAND`, `DPAREN_ARITHMETIC`, `ARITH_FOR_COMMAND`, `SELECT_COMMAND`) can hide dead paths in specific builds.
