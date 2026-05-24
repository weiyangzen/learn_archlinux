# Research: sources/graphics/mesa/src/asahi/lib/wrap.c

Source group: `group-020804-69e3f3074d14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/asahi/lib/pool.c`
- **Purpose**
  - Implements a grow-only transient memory pool for AGX command/data uploads.
  - Optimizes small frequent uploads by bump-allocating inside a current BO slab, allocating new slabs only when needed.
- **Important symbols/config**
  - `POOL_SLAB_SIZE` = `256 * 1024` bytes default slab size.
  - `agx_pool_alloc_backing(...)`: creates BO via `agx_bo_create`, appends to `pool->bos`, resets transient cursor.
  - `agx_pool_init(...)`: zero-inits pool, stores device/flags/label, optional preallocation.
  - `agx_pool_cleanup(...)`: unreferences all BOs and finalizes dynarray.
  - `agx_pool_alloc_aligned_with_bo(...)`: alignment-checked bump allocator; grows slab when exhausted.
  - `agx_pool_upload*`: alloc + memcpy + return GPU VA.
  - Growth policy: new BO size is `ALIGN_POT(MAX2(POOL_SLAB_SIZE, sz), 16384)`.
- **Dependencies**
  - Internal Asahi types/APIs: `struct agx_bo`, `agx_bo_create`, `agx_bo_map`, `agx_bo_unreference`, `agx_device`.
  - Mesa util macros/helpers: `util_dynarray_*`, `ALIGN_POT`, `MAX2`, `util_next_power_of_two`, `unlikely`.
- **Integration role**
  - Core utility for batch/command-pool lifetime allocations shared by higher-level GL/Vulkan submission code.
  - Provides both CPU pointer and GPU VA (`struct agx_ptr`) for immediate upload/use.
- **Risks/edge cases**
  - Boundary check uses `(offset + sz) >= POOL_SLAB_SIZE`; exact-end fit is rejected (intentional conservatism or potential off-by-one policy choice).
  - `transient_offset` is `unsigned`; very large cumulative usage per BO could overflow in theory (likely bounded by slab lifecycle).
  - `agx_pool_upload` alignment is `next_power_of_two(sz)`; unusual `sz` values depend on util helper behavior.
- **Study notes**
  - This is a classic linear allocator with slab chaining; reset only via pool destruction.
  - `out_bo` path is important for callers that must retain BO identity alongside returned GPU address.

### `sources/graphics/mesa/src/asahi/lib/pool.h`
- **Purpose**
  - Public interface/struct definition for the AGX grow-only pool allocator used for transient GPU-visible allocations.
- **Important symbols/config**
  - `struct agx_pool` fields:
    - `dev`: parent device.
    - `bos`: owned BO list.
    - `transient_bo`, `transient_offset`: current bump-allocation state.
    - `create_flags`, `label`: BO creation metadata propagation.
  - API surface:
    - Lifecycle: `agx_pool_init`, `agx_pool_cleanup`.
    - Allocation: `agx_pool_alloc_aligned_with_bo`, inline `agx_pool_alloc_aligned`.
    - Upload: `agx_pool_upload`, `agx_pool_upload_aligned_with_bo`, inline `agx_pool_upload_aligned`.
- **Dependencies**
  - `agx_bo.h` (`struct agx_ptr`, BO types), `util/u_dynarray.h`, standard `stddef.h`.
- **Integration role**
  - Contract consumed by command submission and transient object builders; encapsulates BO ownership and allocation policy.
- **Risks/edge cases**
  - Thread-safety not indicated; likely caller-synchronized.
  - Lifetime semantics are pool-wide; misuse could retain pointers past cleanup.
- **Study notes**
  - Header documents intended ownership model (batch/command-pool scoped), which is key to correct usage and avoiding per-object frees.

### `sources/graphics/mesa/src/asahi/lib/wrap.c`
- **Purpose**
  - macOS-only IOKit interposition layer to trace AGX user-kernel IPC, decode command streams, and track allocations for reverse engineering/debug.
- **Important symbols/config**
  - `HANDLE(x) (x ^ (1 << 29))`: synthetic handle transform for shared-memory IDs.
  - `enum agx_selector`: known AGX external method selectors (e.g., `SET_API`, `ALLOCATE_MEM`, `SUBMIT_COMMAND_BUFFERS`).
  - `metal_connection`: heuristic-selected connection to reduce noise to Metal traffic.
  - `decode_ctx`: global decode context initialized lazily (`agxdecode_new_context`).
  - Structs:
    - `IOAccelCommandQueueSubmitArgs_Command` (submit args fragment).
    - `agx_allocate_resource_resp` (GPU/CPU VA, handle, sizes, guid, etc).
  - Wrapper families:
    - `wrap_Method` / `wrap_AsyncMethod` core logic.
    - Scalar/struct forwarding helpers.
    - DataQueue notification/dequeue tracing wrappers.
  - `DYLD_INTERPOSE(...)` installs hooks over IOKit calls.
- **Dependencies**
  - macOS frameworks: `IOKit/*`, `mach/*`, `dlfcn`, `unistd`.
  - Asahi decode/util headers: `decode.h`, `util.h`, `dyld_interpose.h`, `u_hexdump`.
  - Runtime calls: `IOConnectCallMethod`, `IOConnectCallAsyncMethod`, queue APIs.
- **Integration role**
  - Sits between client and IOKit at runtime via dynamic linker interpose; captures command submission and memory lifecycle to feed `agxdecode_*` tooling.
  - Bridges opaque kernel interfaces to analyzable artifacts (synthetic BO tracking, hexdumps, frame stepping).
- **Risks/edge cases**
  - Heavy reliance on `assert`; malformed/unexpected traffic can abort process.
  - Heuristic `metal_connection` detection may miss or misclassify multi-client scenarios.
  - Assumed struct sizes/field layouts are OS-version sensitive; breakage possible across macOS releases.
  - Verbose dumping may expose sensitive data and significantly affect timing/perf.
  - Global mutable state (`metal_connection`, `decode_ctx`) implies non-thread-safe behavior.
- **Study notes**
  - Key path to understand first: `AGX_SELECTOR_SUBMIT_COMMAND_BUFFERS` -> parse submit struct -> `agxdecode_cmdstream(...)` -> `agxdecode_next_frame()`.
  - Allocation tracking logic in `CREATE_SHMEM`/`ALLOCATE_MEM` and free paths is central for correlating handles to mapped memory during decode.


