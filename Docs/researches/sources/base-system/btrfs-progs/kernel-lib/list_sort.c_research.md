# Research: sources/base-system/btrfs-progs/kernel-lib/list_sort.c

## Purpose
Implements stable merge-sort for intrusive doubly-linked lists (`struct list_head`) in btrfs-progs.

## Important symbols/config
- `list_sort(priv, head, cmp)`: exported sort entry point.
- Internal helpers:
  - `merge(...)`: merges two forward-only null-terminated runs.
  - `merge_and_restore_back_links(...)`: final merge while reconstructing `prev` pointers and circular head linkage.
- `MAX_LIST_LENGTH_BITS` (20) caps partial list levels and warns for excessively long lists.

## Dependencies
- `kernel-lib/list.h` and `kernel-lib/list_sort.h`.
- `kerncompat.h`, `string.h`, `stdio.h`.

## Integration role
Gives kernel-equivalent list sorting behavior for callers that need in-place stable ordering without array conversion.

## Risks
- `cmp` must obey strict ordering expectations; inconsistent comparator can produce undefined ordering.
- Extremely long lists trigger a warning and reduced efficiency.
- Sort mutates list structure directly; callers must ensure exclusive access.

## Study notes
Algorithm uses bottom-up merge with a `part[]` run stack, similar to kernel implementation, optimized to avoid a separate backward-link restoration pass.
