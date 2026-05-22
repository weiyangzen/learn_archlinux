# Research: sources/base-system/btrfs-progs/kernel-lib/list_sort.h

## Purpose
Declares the public list sorting interface used by btrfs-progs.

## Important symbols/config
- Forward declaration: `struct list_head`.
- API: `void list_sort(void *priv, struct list_head *head, int (*cmp)(...));`

## Dependencies
- Depends on `list.h` data model at call sites but keeps header lightweight via forward declaration.

## Integration role
Serves as the stable include contract between callers and `list_sort.c` implementation.

## Risks
- API contract requires comparator correctness; header itself has no guardrails.

## Study notes
Minimal wrapper header; behavior details live entirely in `list_sort.c`.
