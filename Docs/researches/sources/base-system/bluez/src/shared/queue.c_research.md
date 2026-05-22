# Research: sources/base-system/bluez/src/shared/queue.c

## Purpose
Simple singly-linked queue/list utility with refcounted container, traversal, search, and conditional removal helpers.

## Important symbols/config
- Container: `struct queue` (`head`, `tail`, `entries`, atomic `ref_count`).
- Insert/remove primitives: `queue_push_*`, `queue_pop_head`, `queue_remove`, `queue_remove_if`, `queue_remove_all`.
- Traversal/search: `queue_foreach`, `queue_find`, `queue_get_entries`.

## Dependencies
- Internal alloc helpers from `util.h`.

## Integration role
Foundational collection type heavily used across shared modules (`mgmt`, `mcp`, `micp`, `rap`, etc.).

## Risks
- Not thread-safe despite atomic container refcount; concurrent mutation without external locking is unsafe.
- `queue_foreach` mutation semantics depend on refcount trick and can be subtle for callback authors.

## Study notes
- Supports default pointer-equality matching when no match callback provided.
