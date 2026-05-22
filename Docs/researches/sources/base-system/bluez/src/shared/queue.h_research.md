# Research: sources/base-system/bluez/src/shared/queue.h

## Purpose
Queue API declarations and entry node definition for BlueZ shared linked-list queue.

## Important symbols/config
- Opaque `struct queue` plus public `struct queue_entry { data, next }` for iteration.
- Mutation/search APIs and callback typedefs (`queue_destroy_func_t`, `queue_match_func_t`, `queue_foreach_func_t`).

## Dependencies
- `stdbool.h`.

## Integration role
Provides low-overhead common collection contract across BlueZ shared subsystem code.

## Risks
- Exposing `queue_entry` enables external traversal but can encourage unsafe direct manipulation.

## Study notes
- Companion implementation is in `queue.c` with non-thread-safe semantics.
