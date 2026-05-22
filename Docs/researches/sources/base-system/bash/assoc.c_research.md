# Research: `sources/base-system/bash/assoc.c`

## Purpose
Implements associative-array operations as wrappers around Bash hash tables: insertion/replacement/removal, transformations, serialization, and list conversion.

## Important symbols/config
- Lifecycle: `assoc_dispose`, `assoc_flush`.
- Core access/mutation: `assoc_insert`, `assoc_replace`, `assoc_remove`, `assoc_reference`.
- String/list transforms: `assoc_to_kvpair`, `assoc_to_assign`, `assoc_to_word_list`, `assoc_keys_to_word_list`, `assoc_to_kvpair_list`, `assoc_to_string`.
- Bulk value transforms: `assoc_quote*`, `assoc_dequote*`, `assoc_remove_quoted_nulls`.

## Dependencies
- `hashlib` bucket API (`hash_search/items/remove/flush`).
- Shell quoting and pattern substitution helpers.
- `WORD_LIST` utilities.

## Integration role
Low-level associative backend used primarily by `arrayfunc.c` and variable-management code to realize `declare -A` behavior and associative expansions.

## Risks
- Ownership conventions are subtle (e.g., `assoc_insert` may free provided key when replacing existing bucket key).
- Iteration order follows hash buckets, not insertion order; serialization output order is unstable.

## Study notes
- For bugs involving assignment leaks or key lifetime, inspect `assoc_insert`/`assoc_replace` first.
