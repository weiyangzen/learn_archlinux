## Chunk `chunk-d89c71462d2f-00002-of-00003` (`vk_mem_alloc.h`, bytes 262144–524288)

### Purpose
This chunk implements VMA’s core allocation engines and orchestration layers:
- `VmaBlockMetadata_Linear`: linear/ring-buffer/double-stack suballocation metadata.
- `VmaBlockMetadata_TLSF`: general-purpose free-list allocator (TLSF-style) for block suballocation.
- `VmaBlockVector`: per-memory-type block manager that allocates/frees across `VkDeviceMemory` blocks.
- `VmaDefragmentationContext_T`: pass-based defragmentation planner/executor.
- `VmaVirtualBlock_T`: virtual-only allocator wrapper choosing linear vs TLSF metadata.
- `VmaAllocator_T`: top-level allocator state, Vulkan function wiring, memory-type selection, dedicated vs pooled routing.
- `VmaDeviceMemoryBlock` / `VmaAllocation_T`: runtime allocation objects, map/unmap, binding, metadata linkage.

### Important symbols and configuration
- Algorithms and modes:
  - `SECOND_VECTOR_EMPTY`, `SECOND_VECTOR_RING_BUFFER`, `SECOND_VECTOR_DOUBLE_STACK` in linear metadata.
  - TLSF constants: `SECOND_LEVEL_INDEX`, `SMALL_BUFFER_SIZE`, `MEMORY_CLASS_SHIFT`, `MAX_MEMORY_CLASSES`.
- Strategy flags affecting search:
  - `VMA_ALLOCATION_CREATE_STRATEGY_MIN_TIME_BIT`
  - `VMA_ALLOCATION_CREATE_STRATEGY_MIN_MEMORY_BIT`
  - `VMA_ALLOCATION_CREATE_STRATEGY_MIN_OFFSET_BIT`
- Allocation behavior flags:
  - `VMA_ALLOCATION_CREATE_UPPER_ADDRESS_BIT` (linear only)
  - `VMA_ALLOCATION_CREATE_DEDICATED_MEMORY_BIT`
  - `VMA_ALLOCATION_CREATE_NEVER_ALLOCATE_BIT`
  - host access / mapped flags.
- Feature-gating macros heavily shape compiled behavior:
  - `VMA_STATS_STRING_ENABLED`, `VMA_MEMORY_BUDGET`, `VMA_BUFFER_DEVICE_ADDRESS`,
  - `VMA_DEDICATED_ALLOCATION`, `VMA_BIND_MEMORY2`,
  - `VMA_KHR_MAINTENANCE4`, `VMA_KHR_MAINTENANCE5`,
  - `VMA_EXTERNAL_MEMORY`, `VMA_EXTERNAL_MEMORY_WIN32`,
  - debug/corruption macros (`VMA_DEBUG_MARGIN`, `VMA_DEBUG_DETECT_CORRUPTION`).

### Dependencies
- Vulkan API entry points are injected into `VmaAllocator_T::m_VulkanFunctions` and validated.
- Internal helpers: alignment (`VmaAlignUp/Down`), page-granularity conflict checks, binary-search helpers, intrusive lists, pool allocators, atomics, mutex/RW-mutex wrappers.
- `VmaBlockMetadata` polymorphic base is central: block vector and virtual block depend on it uniformly.

### Integration role
- Allocation path:
  - `VmaAllocator_T::AllocateMemory` picks memory type and pool/dedicated path.
  - `VmaBlockVector` picks existing block or creates a new `VkDeviceMemory` block.
  - Block metadata (`Linear` or `TLSF`) creates/commits suballocation requests.
  - `VmaAllocation_T` stores allocation identity, mapping state, metadata handle.
- Free path:
  - routes by allocation type (block-backed vs dedicated), updates budgets/statistics, may destroy empty blocks.
- Defragmentation:
  - uses metadata iteration APIs (`GetAllocationListBegin`, `GetNextAllocation`, `GetNextFreeRegionSize`) to plan moves and commit temporary allocations.
- Virtual allocations:
  - `VmaVirtualBlock_T` reuses the same metadata engines without real Vulkan memory.

### Risks and edge cases to study
- Linear allocator mode exclusivity is strict: mixing ring-buffer and double-stack usage triggers critical asserts.
- Many correctness assumptions are assert-driven (`VMA_ASSERT`, `VMA_HEAVY_ASSERT`); release behavior depends on build config.
- Fragmentation/compaction complexity in `CleanupAfterFree` can be error-prone; null-item counters must stay consistent.
- Potentially suspicious detail to audit: in linear `AddStatistics` ring-buffer branch, `nextAlloc2ndIndex` starts from `m_1stNullItemsBeginCount` (cross-vector coupling).
- Defragmentation relies on iterative heuristics and pass limits; behavior varies significantly by algorithm flag.
- Dynamic function import/feature flags must match runtime/headers/extensions or allocator asserts/fails early.

### Study notes
- This chunk is the architectural center of VMA: metadata algorithms + block management + top-level policy.
- The linear allocator is optimized for append/pop patterns and special upper-address use; TLSF is the general fragmented case.
- Read next chunk with focus on:
  - completion of `VmaAllocator_T::CalculateStatistics` and remaining public API plumbing,
  - dedicated allocation free path details,
  - budget update flow (`VMA_MEMORY_BUDGET`) and thread-safety boundaries.
