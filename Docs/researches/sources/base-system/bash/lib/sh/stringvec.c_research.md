# File Research: sources/base-system/bash/lib/sh/stringvec.c

## Purpose
Manages null-terminated `char **` vectors: allocation, copy, search/remove, sort, and conversion to/from shell word lists.

## Important Symbols/Config
- Allocation APIs: `strvec_create/mcreate/resize/mresize`
- Core ops: `strvec_len`, `strvec_flush`, `strvec_dispose`, `strvec_remove`, `strvec_search`, `strvec_copy`
- Sorting comparators: `strvec_posixcmp`, `strvec_strcmp`, `strvec_sort`
- Conversion: `strvec_from_word_list`, `strvec_to_word_list`

## Dependencies
- Allocation wrappers: `xmalloc`, `xreallocarray`, `reallocarray`
- Shell list APIs/types: `WORD_LIST`, `WORD_DESC`, `make_bare_word`, `make_word_list`, `REVERSE_LIST`
- Locale-sensitive collation via `strcoll` (when available)

## Integration Role
Backbone utility for argument/environment-like string arrays throughout Bash internals.

## Risks
- Caller must respect NULL termination; many routines assume correct termination.
- `strcoll` vs bytewise fallback can change ordering behavior by locale/build.

## Study Notes
`strvec_to_word_list` has an `alloc` mode that changes ownership semantics; review callsites for lifetime correctness.
