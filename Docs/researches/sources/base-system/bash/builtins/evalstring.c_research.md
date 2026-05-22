# Research: sources/base-system/bash/builtins/evalstring.c

Purpose: Central string-eval engine for parsing/executing shell code fragments and command strings.

Important symbols/config:
- Core APIs: `parse_and_execute`, `parse_string`, `evalstring`, `parse_and_execute_cleanup`.
- Optimization helpers: `should_optimize_fork`, `should_suppress_fork`, `can_optimize_connection`, `optimize_*` functions.
- Utility I/O path: `open_redir_file`, `cat_file` (for optimized substitution scenarios).
- Global depth: `parse_and_execute_level`.

Dependencies:
- Deep integration with parser, executor, job/trap/signal handling, history, alias expansion, unwind-protect stack.
- Uses `SEVAL_*` flags from `common.h` to tune behavior.

Integration role:
- Shared execution core behind `eval`, `source`, command substitutions, and parser validation routines.
- Responsible for robust longjmp/error handling and restoration of shell global state.

Risks:
- Very high control-flow complexity due to setjmp/longjmp and nested cleanup rules.
- Optimized no-fork paths are performance-critical but fragile under trap/subshell/alias edge cases.

Study notes:
- Changes here are high impact; pair code review with focused tests for trap, syntax-error, and interrupt transitions.
