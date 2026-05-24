# Research: sources/multimedia/sof/test/ztest/unit/common/alloc.c

Source group: `group-026124-991e988babaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/ztest/unit/common/alloc.c`

### Purpose
Test-time allocator wrappers for SOF unit tests under Zephyr. This file replaces production allocation/free paths with libc-backed implementations and hard-fails tests on allocation failure.

### Important Symbols / Configuration
- `__wrap_rzalloc(uint32_t flags, size_t bytes)`
  - Ignores `flags`.
  - Uses `malloc(bytes)`, asserts non-null via `zassert_not_null`, zeroes memory with `memset`.
- `__wrap_rfree(void *ptr)`
  - Direct `free(ptr)`.
- `__wrap_sof_heap_alloc(struct k_heap *heap, uint32_t flags, size_t bytes, size_t alignment)`
  - Ignores `flags` and `heap`.
  - If `alignment != 0`, uses `aligned_alloc(alignment, ALIGN_UP(bytes, alignment))`; otherwise `malloc(bytes)`.
  - Asserts non-null.
- `__wrap_sof_heap_free(struct k_heap *heap, void *ptr)`
  - Ignores `heap`, calls `free(ptr)`.
- `__wrap_sof_sys_heap_get(void)`
  - Returns `NULL` (stubbed heap provider).

### Dependencies
- Zephyr test framework: `#include <zephyr/ztest.h>` (`zassert_not_null`).
- SOF common macros: `#include <sof/common.h>` (`ALIGN_UP`).
- C stdlib/string APIs: `malloc`, `free`, `aligned_alloc`, `memset`.
- Forward declaration: `struct k_heap;` (opaque for wrappers).

### Integration Role
- Linker-wrap style test doubles (`__wrap_*`) for allocation APIs likely used by unit tests to avoid real SOF heap infrastructure.
- Ensures deterministic test behavior: allocation failures become immediate assertion failures instead of propagating nullable pointers through test logic.
- `__wrap_sof_sys_heap_get` being `NULL` indicates tests using these wrappers should not depend on a real system heap handle.

### Risks / Edge Cases
- `aligned_alloc` requires valid alignment and size multiple of alignment; code compensates size via `ALIGN_UP` but does not validate alignment value itself.
- Hard assertions on allocation failure make OOM unrecoverable in tests (good for strictness, but limits negative-path testing unless separately mocked).
- Returning `NULL` from `__wrap_sof_sys_heap_get` can break tests that dereference heap handles without guard logic.

### Study Notes
- Confirm where linker wrapping is configured (build flags / linker options) to verify these wrappers are active for the intended test targets.
- Cross-check tests for any expected behavior tied to `flags` or `heap`; here both are intentionally ignored.
- If future tests need allocation-failure scenarios, this file may need controllable fault-injection hooks instead of unconditional `zassert_not_null`.

