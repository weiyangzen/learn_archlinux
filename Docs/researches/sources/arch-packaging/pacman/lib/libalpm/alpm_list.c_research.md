# Research: sources/arch-packaging/pacman/lib/libalpm/alpm_list.c

## Purpose
Standalone generic doubly linked list implementation used across libalpm and exposed publicly.

## Important Symbols / Config
- Allocation/free helpers: `alpm_list_add/append`, `alpm_list_free`, `alpm_list_free_inner`.
- Structural operations: `alpm_list_join`, `alpm_list_msort`, `alpm_list_mmerge`, `alpm_list_reverse`.
- Removal/find operations: `alpm_list_remove[_str]`, `alpm_list_find[_ptr|_str]`.
- Diff/comparison helpers: `alpm_list_diff`, `alpm_list_diff_sorted`, `alpm_list_cmp_unsorted`.
- Uses head-node `prev` as tail back-reference (nonstandard but intentional optimization).

## Dependencies
- Only libc (`stdlib.h`, `string.h`); intentionally no other libalpm headers.

## Integration Role
- Foundational container for almost every libalpm subsystem (package metadata lists, DB lists, callbacks, payload lists).

## Risks
- Tail-via-head-`prev` invariant is subtle; incorrect manual mutation can corrupt list behavior.
- Several APIs are shallow-copy by design; ownership expectations must be explicit at call sites.
- `alpm_list_nth` assumes valid index (no bounds check).

## Study Notes
- File is intentionally kept reusable/standalone; symbol visibility set explicitly via `SYMEXPORT`.
