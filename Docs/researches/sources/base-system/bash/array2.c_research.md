# Research: `sources/base-system/bash/array2.c`

## Purpose
Alternate indexed-array backend (`ALT_ARRAY_IMPLEMENTATION`) using a sparse pointer array with dynamic resizing, instead of a linked list.

## Important symbols/config
- Capacity controls: `ARRAY_DEFAULT_SIZE`, `ARRAY_MAX_DOUBLE`, `array_alloc/resize/expand`.
- Core ops mirror `array.c`: create/flush/dispose/copy/slice/walk/shift/rshift/insert/remove/reference.
- Traversal helpers return indexes: `element_forw`, `element_back`.
- Export/conversion functions parallel linked-list implementation.

## Dependencies
- Same shell helpers as `array.c` (word list, quoting, pattern substitution).
- Memory wrappers and index conversion utilities.

## Integration role
Drop-in array backend selected at compile time; intended to optimize index-based access patterns by avoiding linked traversal.

## Risks
- Manual capacity/index bookkeeping is error-prone; several branches update `first_index/max_index/num_elements`.
- `array_insert` currently returns `0` on replace and `-1` after successful new insert (non-intuitive success code pattern for the add path); callers must not treat return as strict success boolean.
- Sparse arrays with very large indexes may inflate allocation growth.

## Study notes
- Compare behavior parity with `array.c` for shifts and negative-index scenarios.
- Validate caller assumptions about `array_insert` return values.
