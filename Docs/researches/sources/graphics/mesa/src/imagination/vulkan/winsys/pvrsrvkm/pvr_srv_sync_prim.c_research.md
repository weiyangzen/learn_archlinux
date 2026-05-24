# Research: sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_sync_prim.c

Source group: `group-021455-201b31fe5b77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_sync_prim.c`

**Purpose**
Implements allocation lifecycle for PVRSRV sync primitives in the Vulkan winsys layer: create/destroy one kernel sync-primitive block, then carve per-primitive slots from it.

**Important symbols/configuration**
- `PVR_SRV_SYNC_PRIM_VALUE_SIZE = 4`: each sync primitive consumes 4 bytes in the block.
- `pvr_srv_sync_prim_block_init()`: calls `pvr_srv_alloc_sync_primitive_block()`, stores block handle/FW base address, derives `max_count`, initializes `util_idalloc_mt`.
- `pvr_srv_sync_prim_block_finish()`: tears down ID allocator and frees kernel block.
- `pvr_srv_sync_prim_alloc()`: host-allocates `struct pvr_srv_sync_prim`, reserves an ID, computes `offset = id * 4`, initializes `value = 0`.
- `pvr_srv_sync_prim_free()`: writes zero to kernel sync slot via `pvr_srv_set_sync_primitive()`, then returns ID to allocator and frees host struct.

**Dependencies**
- PVRSRV bridge/services: `pvr_srv_alloc_sync_primitive_block`, `pvr_srv_free_sync_primitive_block`, `pvr_srv_set_sync_primitive`.
- Mesa utilities: `util_idalloc_mt`, `simple_mtx`, logging (`mesa_logw`), Vulkan alloc/error helpers (`vk_alloc`, `vk_free`, `vk_errorf`).
- Integrates through `struct pvr_srv_winsys` (`render_fd`, allocator callbacks, `sync_prim_ctx`).

**Integration role**
Acts as a low-level synchronization resource manager used by higher Vulkan driver code that needs firmware-visible sync addresses and reusable sync slots.

**Risks / caveats**
- Explicit FIXME: ID allocator may expand past `max_count`; overflow IDs are freed, but expansion memory may be wasted.
- Explicit TODO: allocator backend mismatch concern (`util_idalloc_mt_init` using `ralloc` vs Vulkan allocator strategy).
- On zeroing failure in `pvr_srv_sync_prim_free()`, code intentionally leaks the ID to avoid reusing a potentially non-zero/unsafe slot.
- Locking directly uses `allocator.mutex` + raw `util_idalloc_alloc(&...buf)`, which is correct here but tightly coupled to allocator internals.
- `sync_prim->value` is only local state in this unit; correctness depends on external code updating kernel-visible state as needed.

**Study notes**
- Verify all call sites enforce init/finish ordering for `sync_prim_ctx`.
- Trace where `sync_prim->value` is consumed/advanced to confirm host vs firmware state model.
- Check whether sync-prim exhaustion is recoverable in real workloads, given intentional slot loss on certain failures.

---

## FILE: `sources/graphics/mesa/src/imagination/vulkan/winsys/pvrsrvkm/pvr_srv_sync_prim.h`

**Purpose**
Defines sync-primitive context/object data structures and public API for this winsys submodule.

**Important symbols/configuration**
- `struct pvr_srv_sync_prim_ctx`: owns kernel block metadata (`block_handle`, `block_fw_addr`), multithreaded ID allocator, and `max_count`.
- `struct pvr_srv_sync_prim`: per-allocation object with back-pointer to context, byte `offset`, and cached `value`.
- API: `pvr_srv_sync_prim_block_init/finish`, `pvr_srv_sync_prim_alloc/free`.
- Inline helper `pvr_srv_sync_prim_get_fw_addr()`: returns firmware address as `block_fw_addr + offset`.

**Dependencies**
- Vulkan base types (`VkResult`, fixed-width integers).
- Mesa ID allocator (`util/u_idalloc.h`).
- Forward-declared `struct pvr_srv_winsys` ties this API to winsys state.

**Integration role**
Provides the interface consumed by other Imagination Vulkan winsys/driver code to obtain firmware-addressable sync primitives without exposing bridge-call details.

**Risks / caveats**
- `block_fw_addr + offset` assumes no overflow and stable 32-bit firmware addressing.
- Header documents structure but not ownership/threading contracts in detail; callers must rely on implementation behavior.

**Study notes**
- Confirm all users treat `offset` as byte offset (not index).
- Review whether any callers bypass `pvr_srv_sync_prim_get_fw_addr()` and recompute addresses inconsistently.

