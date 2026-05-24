# Research: sources/graphics/mesa/src/freedreno/vulkan/ion/ion_4.19.h

Source group: `group-020965-860f3f614d50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/vulkan/ion/ion.h`

- **Purpose:** Legacy ION UAPI header (auto-generated from kernel/libion) exposing userspace ABI for buffer allocation/mapping/free via `/dev/ion` ioctls.
- **Important symbols/config:**
  - `ion_user_handle_t` handle type (`int`).
  - Heap taxonomy: `enum ion_heap_type` and heap masks like `ION_HEAP_SYSTEM_MASK`, `ION_HEAP_CARVEOUT_MASK`.
  - Cache flags: `ION_FLAG_CACHED`, `ION_FLAG_CACHED_NEEDS_SYNC`.
  - Core payload structs: `ion_allocation_data`, `ion_fd_data`, `ion_handle_data`, `ion_custom_data`.
  - Ioctls: `ION_IOC_ALLOC`, `ION_IOC_FREE`, `ION_IOC_MAP`, `ION_IOC_SHARE`, `ION_IOC_IMPORT`, `ION_IOC_SYNC`, `ION_IOC_CUSTOM`.
- **Dependencies:** Linux UAPI headers `linux/ioctl.h`, `linux/types.h`; kernel ION driver ABI stability.
- **Integration role:** Compatibility contract for freedreno Vulkan ION path to allocate/import/share syncable GPU buffers on kernels exposing old ION ioctl set.
- **Risks:**
  - ABI is legacy/deprecated in newer Android/Linux stacks (dma-buf heaps migration).
  - `size_t` in ioctl struct fields can vary by userspace bitness; ABI expectations must match kernel/userspace architecture.
  - Auto-generated header: manual edits can desync ABI and break ioctl payload layout.
- **Study notes:** Track call sites using these ioctls and confirm fallback/selection logic versus newer ION ABI (`ion_4.19.h`) and non-ION allocators.

## `sources/graphics/mesa/src/freedreno/vulkan/ion/ion_4.19.h`

- **Purpose:** Newer ION UAPI variant (4.19-era style) for ABI-versioned allocation and heap enumeration/query.
- **Important symbols/config:**
  - Extended heap constants: `ion_heap_type_ext`, `ion_heap_id`, `ION_NUM_MAX_HEAPS`.
  - New alloc struct: `ion_new_allocation_data` (`len`, `heap_id_mask`, `flags`, returned `fd`).
  - Heap discovery structs: `ion_heap_data`, `ion_heap_query`, `MAX_HEAP_NAME`.
  - Ioctls: `ION_IOC_NEW_ALLOC`, `ION_IOC_HEAP_QUERY`, `ION_IOC_ABI_VERSION`.
- **Dependencies:** `linux/ioctl.h`, `linux/types.h`; kernel support for new ION ioctls and ABI version reporting.
- **Integration role:** Enables runtime heap discovery and fd-based allocation path for newer kernels without relying on legacy handle/free/map workflow.
- **Risks:**
  - `ion_heap_id` uses `ION_HEAP_TYPE_SYSTEM` but this file does not define it; successful compile depends on include order or external definition.
  - ABI/version gating required: calling new ioctls on old kernels will fail.
  - Heap mask semantics changed from legacy enum-to-mask assumptions; incorrect mask construction can select wrong heap.
- **Study notes:** Verify where ABI probing occurs (`ION_IOC_ABI_VERSION`) and how code switches between legacy/new headers; audit include graph for `ION_HEAP_TYPE_SYSTEM` resolution.

