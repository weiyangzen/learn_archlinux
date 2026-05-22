# Research: sources/base-system/bash/lib/intl/tsearch.c

## Purpose
Fallback implementation of `tsearch`/`tfind`/`tdelete`/`twalk` using red-black trees for systems lacking reliable native support.

## Important Symbols / Config
- Node model: `struct node_t { key, left, right, red }`.
- Core routines: `__tsearch`, `__tfind`, `__tdelete`, `__twalk` (weak-aliased to standard names when available).
- Insert balancing helper: `maybe_split_for_insert`.
- Optional glibc-only destroy helper: `__tdestroy`.
- Debug invariant checks via `DEBUGGING` + `CHECK_TREE` machinery.

## Dependencies
- Uses `tsearch.h` when built in libintl context, otherwise `<search.h>`.
- Requires comparator/action callbacks from callers.

## Integration Role
Portable tree container backend used by gettext internals on platforms without suitable libc search-tree functions.

## Risks / Edge Cases
- Delete algorithm is complex and subtle; high regression risk if modified casually.
- `tdelete` return semantics are historically awkward (not ideal success/failure API).
- No parent pointers; uses fixed-depth parent stack assumptions (with abort on overflow).

## Study Notes
- Canonical behavior follows old glibc implementation; good to compare against libc expectations during portability debugging.
