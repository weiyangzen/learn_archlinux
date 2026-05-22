# Research: sources/base-system/bash/make_cmd.h

## Purpose
Declares parser-construction APIs from `make_cmd.c` for word, redirection, and command-node creation.

## Important symbols
- Initialization/state: `here_doc_first_line`, `cmd_init`.
- Word APIs: `alloc_word_desc`, `make_word*`, `make_word_list`, `add_string_to_list` macro.
- Command constructors: `make_command`, connectors, loop/conditional/case/function/subshell/coproc creators.
- Redirection/here-doc: `make_here_document`, `make_redirection`.
- Parse cleanup/fixups: `clean_simple_command`, `connect_async_list`.

## Dependencies and integration role
Shared by parser implementation (`parse.y` and parser helpers) to instantiate uniform AST nodes used by executor.

## Risks and study notes
- Header surface is broad; API contracts assume correct ownership/ordering conventions from parser callers.
