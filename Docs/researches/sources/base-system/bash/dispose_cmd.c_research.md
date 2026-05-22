# Research: sources/base-system/bash/dispose_cmd.c

## Purpose
Defines destruction/freeing logic for Bash command AST objects and related containers, ensuring parser/executor allocations are reclaimed correctly.

## Important Symbols / Functions
- Core teardown APIs:
  - `dispose_command`
  - `dispose_word`, `dispose_word_desc`, `dispose_words`
  - `dispose_redirects`
  - `dispose_function_def_contents`, `dispose_function_def`
  - unwind wrappers: `uw_dispose_command`, `uw_dispose_words`
- Conditional support:
  - `dispose_cond_node` under `COND_COMMAND`
  - `dispose_word_array` under `INCLUDE_UNUSED`
- `dispose_command` switch mirrors command variants and recursively frees nested objects.
- Uses object caches (`wdcache`, `wlcache`) for `WORD_DESC`/`WORD_LIST` reclamation.

## Dependencies
- Depends on structure definitions in `shell.h` and macros/helpers like `FREE`, `ocache_free`.
- Error path uses `command_error(..., CMDERR_BADTYPE, ...)` from `error.c`.
- Build-time flags decide supported command variants (`SELECT_COMMAND`, `ARITH_FOR_COMMAND`, `DPAREN_ARITHMETIC`, `COND_COMMAND`).

## Integration Role
Critical counterpart to `copy_cmd.c` and parser/executor allocation flows. Prevents long-lived shells from leaking AST objects during loops, parse failures, and command replacement.

## Risks
- Incomplete switch handling for future command types can trigger `CMDERR_BADTYPE` and leaks.
- Must stay consistent with allocation strategy (cache vs `malloc`) for each object type.
- Recursive disposal depth may matter under deeply nested scripts.

## Study Notes
- Verify symmetry with constructors/copy routines during refactors.
- Use this file as ownership source-of-truth when adding fields to command structs.
