# Research: sources/base-system/bash/copy_cmd.c

## Purpose
Implements deep-copy utilities for Bash AST/execution structures (`COMMAND`, redirects, words, function defs). Primarily used where command trees must be duplicated safely.

## Important Symbols / Functions
- Public entry points:
  - `copy_word`, `copy_word_list`
  - `copy_redirect`, `copy_redirects`
  - `copy_function_def_contents`, `copy_function_def`
  - `copy_command` (main dispatcher)
- Internal typed copiers per command kind:
  - `copy_for_command`, `copy_arith_for_command` (feature-gated)
  - `copy_group_command`, `copy_subshell_command`, `copy_coproc_command`
  - `copy_case_command` + clause helpers
  - `copy_while_command`, `copy_if_command`, `copy_simple_command`
  - `copy_arith_command`, `copy_cond_command` (feature-gated)
- Uses `FASTCOPY` for base struct copy, then deep-copies owned pointer members.

## Dependencies
- Includes `shell.h` data types (`COMMAND`, `WORD_DESC`, `REDIRECT`, etc.).
- Memory/string helpers: `xmalloc`, `savestring`, `make_word_list`, `make_bare_word`, `REVERSE_LIST`.
- Compile-time feature flags from configure: `ARITH_FOR_COMMAND`, `SELECT_COMMAND`, `DPAREN_ARITHMETIC`, `COND_COMMAND`.

## Integration Role
Provides cloning semantics aligned with execution/parser structures. It pairs directly with `dispose_cmd.c` ownership rules so copied trees can be independently freed.

## Risks
- Any new `COMMAND` variant or added pointer field must be mirrored here; otherwise copies become shallow/incomplete.
- Redirect copy logic depends on `instruction` enum coverage; missed enum additions can leak aliasing or data.
- Recursive copies (`COND_COM`, nested command trees) can be stack-heavy on pathological inputs.

## Study Notes
- Read alongside `dispose_cmd.c` to verify ownership symmetry (every allocated field copied here is disposed there).
- For bugs involving function definitions or parser re-use, inspect `copy_command` switch completeness first.
