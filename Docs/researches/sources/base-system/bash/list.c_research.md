# Research: sources/base-system/bash/list.c

## Purpose
Provides minimal generic linked-list utilities shared across Bash structures.

## Important symbols
- `global_error_list`: sentinel object for failed list-removal patterns.
- Active APIs:
  - `list_reverse(GENERIC_LIST *)`
  - `list_length(GENERIC_LIST *)`
  - `list_append(GENERIC_LIST *, GENERIC_LIST *)`
- Conditionally compiled (`INCLUDE_UNUSED`): traversal (`list_walk`, `wlist_walk`) and predicate-removal (`list_remove`).

## Dependencies
- Uses generic node types/macros from `shell.h`.

## Integration role
Utility layer for many parser/runtime list manipulations; avoids duplication in command/word list code.

## Risks and study notes
- Functions mutate links in place; caller must preserve returned head pointers.
- `list_append` is O(n) on head length; repeated appends can become quadratic if misused.
