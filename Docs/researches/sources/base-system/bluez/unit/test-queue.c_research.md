# Research: sources/base-system/bluez/unit/test-queue.c

## Purpose
Regression tests for shared queue container behavior: push/pop order, foreach mutation safety, removal semantics, and insertion after a node.

## Important Symbols / Config
- Core tests: `test_basic`, `test_foreach_destroy`, `test_foreach_remove`, `test_foreach_remove_all`, `test_foreach_remove_backward`, `test_destroy_remove`, `test_push_after`, `test_remove_all`.
- Match helpers: `match_int`, `match_ptr` for `queue_remove_all`.
- Uses global `static_queue` in destroy-remove test to exercise removal during destroy callback.
- Registers 8 tester paths under `/queue/*`.

## Dependencies
- `src/shared/queue.h`, `src/shared/util.h`, `src/shared/tester.h`.
- GLib assertions.

## Integration Role
- Validates core container used widely across BlueZ shared/core modules.
- Focuses on mutation-during-iteration edge cases that can cause UAF/iterator corruption.

## Risks
- Pointer-integer casts (`UINT_TO_PTR`, `PTR_TO_UINT`) assume platform behavior typical in tests; not a generic container correctness proof.
- Single-threaded tests; no concurrency guarantees.

## Study Notes
- Compact reference for expected queue API semantics, especially around safe removal while traversing forward/backward.
