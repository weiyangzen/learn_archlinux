# filelist.c Research

## Purpose
Provides filelist set operations and membership lookup helpers used by conflict and ownership logic.

## Important Symbols And Config
- `_alpm_filelist_difference`.
- `_alpm_filelist_intersection`.
- `alpm_filelist_contains`.
- `_alpm_filelist_sort`.

## Dependencies
- `filelist.h` and libc search/sort APIs (`bsearch`, `qsort`, `strcmp`).

## Integration Role
- Shared low-level utility used by conflict checks and db/package ownership comparisons.

## Risks
- Assumes sorted file arrays for set operations; unsorted inputs produce invalid results.
- Intersection excludes directory-directory collisions by design; callers must align semantics.

## Study Notes
- `_alpm_filelist_pathcmp` normalizes trailing slash behavior (`path` vs `path/`).
