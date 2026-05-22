# File Research: sources/base-system/bash/lib/sh/stringlist.c

## Purpose
Implements `STRINGLIST` lifecycle and utility routines for shell-managed lists of strings.

## Important Symbols/Config
- Constructors/memory: `strlist_create`, `strlist_resize`, `strlist_flush`, `strlist_dispose`
- Transform/combination: `strlist_copy`, `strlist_merge`, `strlist_append`, `strlist_prefix_suffix`
- Conversion: `strlist_from_word_list`, `strlist_to_word_list`
- Iteration/ops: `strlist_remove`, `strlist_sort`, `strlist_walk`, `strlist_print`

## Dependencies
- `strvec_*` functions for underlying `char **` handling
- Shell alloc/helpers: `xmalloc`, `savestring`, `list_length`
- Shell structures: `WORD_LIST`, `GENERIC_LIST`

## Integration Role
Provides a higher-level container abstraction over null-terminated string vectors for shell internals that need counts/capacity and list conversions.

## Risks
- Ownership model is mixed (copy vs alias paths) and must match caller expectations.
- `list_len` bookkeeping can desync if callers mutate underlying list directly.

## Study Notes
Use this alongside `stringvec.c`; this file is mostly container policy while `stringvec.c` owns low-level array semantics.
