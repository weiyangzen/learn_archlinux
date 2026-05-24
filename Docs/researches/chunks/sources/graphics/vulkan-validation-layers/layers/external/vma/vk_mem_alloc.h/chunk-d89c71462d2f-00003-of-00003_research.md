### `sources/graphics/vulkan-validation-layers/layers/external/vma/vk_mem_alloc.h` (chunk `d89c71462d2f-00003-of-00003`)

**Purpose**
This tail chunk contains the core allocator operational methods (`VmaAllocator_T`), the C public API wrappers (`vma*` functions), and a very large embedded user manual section. It bridges internal C++ allocator logic to stable C-style Vulkan-facing APIs and documents expected usage patterns.

**Important symbols and configuration**
- Budget/stat paths: `GetHeapBudgets`, `UpdateVulkanBudget`, `VMA_MEMORY_BUDGET`, `VK_EXT_memory_budget`.
- Allocation info and pool APIs: `GetAllocationInfo/2`, `CreatePool/DestroyPool`, pool stats/corruption checks.
- Vulkan memory ops: `AllocateVulkanMemory`, `FreeVulkanMemory`, bind/map/unmap/flush/invalidate/copy helpers.
- Coherency handling: `GetFlushOrInvalidateRange`, `nonCoherentAtomSize` alignment logic.
- Public API wrappers: `vmaCreateAllocator`, `vmaCreateBuffer/Image`, `vmaAllocateMemory*`, `vmaBind*`, `vmaVirtual*`, defrag and stats APIs.
- Key compile/runtime flags/macros used or documented here: `VMA_VULKAN_VERSION`, `VMA_BIND_MEMORY2`, `VMA_STATS_STRING_ENABLED`, `VMA_DEBUG_*`, `VMA_STATIC_VULKAN_FUNCTIONS`, `VMA_DYNAMIC_VULKAN_FUNCTIONS`, allocator create bits like `VMA_ALLOCATOR_CREATE_*`.

**Dependencies**
- Heavy Vulkan dependency via function-pointer table (`VmaVulkanFunctions`) and extension-gated codepaths (`KHR_bind_memory2`, `KHR_maintenance4/5`, `EXT_memory_budget`, AMD coherent memory, Win32 external memory).
- Internal VMA subsystems: block vectors, dedicated allocation lists, budget counters, mutex/atomic wrappers, JSON writer/string builder for stats dumps.

**Integration role**
- This is the integration seam used by callers: most engine code interacts with `vma*` wrappers, not `VmaAllocator_T` directly.
- It centralizes lifecycle orchestration for buffers/images + allocations (create, bind, destroy), plus diagnostics (stats JSON, corruption checks), defragmentation flow, and virtual allocator utilities.
- Embedded docs in the same header are part of the single-header delivery model and explain required compile model (`#define VMA_IMPLEMENTATION` in exactly one C++ TU).

**Risks and sharp edges**
- Thread-safety is conditional: many wrapper calls assume internal/global mutex configuration; `VMA_ALLOCATOR_CREATE_EXTERNALLY_SYNCHRONIZED_BIT` shifts responsibility to caller.
- Cache maintenance correctness depends on non-coherent alignment; misuse around mapping/flush/invalidate can silently corrupt visibility.
- Extension/feature mismatch risks are explicit (e.g., buffer device address usage without allocator flag returns init failure).
- `VmaPoolCreateInfo::pMemoryAllocateNext` lifetime is caller-managed and must outlive pool; easy source of dangling pointers.
- Aliasing and defragmentation APIs are powerful but require strict user-side synchronization/recreation discipline.
- Budget values may be heuristic fallback on buggy drivers or when `EXT_memory_budget` is unavailable.

**Study notes**
- Read this chunk as three layers: internal methods, thin `vma*` wrappers, then policy/documentation.
- For behavior tracing, follow wrapper → `VmaAllocator_T` method → Vulkan callsite.
- The manual section is authoritative for required flags/extension setup and explains why many assertions/guards exist in the code paths above.
