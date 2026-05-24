## CHUNK Notes: `sources/graphics/vulkan-validation-layers/layers/external/vma/vk_mem_alloc.h` (bytes 0–262144)

### Purpose
This chunk is the front half of the **Vulkan Memory Allocator (VMA) 3.1.0** single-header library: it defines the public API contract (types, flags, structs, function declarations) and begins the implementation internals (configuration, utility code, containers, synchronization, allocation metadata foundations).

### Important symbols / configuration
- **Version + mode**
  - `AMD_VULKAN_MEMORY_ALLOCATOR_H` include guard.
  - `VMA_IMPLEMENTATION` split: declarations first, implementation starts later in same header.
- **Vulkan capability toggles**
  - `VMA_VULKAN_VERSION` autodetected from Vulkan headers (1.0–1.4).
  - Extension-derived feature macros: `VMA_DEDICATED_ALLOCATION`, `VMA_BIND_MEMORY2`, `VMA_MEMORY_BUDGET`, `VMA_BUFFER_DEVICE_ADDRESS`, `VMA_MEMORY_PRIORITY`, `VMA_KHR_MAINTENANCE4/5`, `VMA_EXTERNAL_MEMORY(_WIN32)`.
- **Public API families (major)**
  - Allocator lifecycle: `vmaCreateAllocator`, `vmaDestroyAllocator`.
  - Allocation/pool lifecycle: `vmaAllocateMemory*`, `vmaCreateBuffer/Image`, `vmaFreeMemory*`, `vmaCreatePool`.
  - Mapping/cache ops: `vmaMapMemory`, `vmaUnmapMemory`, `vmaFlush*`, `vmaInvalidate*`, copy helpers.
  - Defragmentation: begin/pass/end API and move structures.
  - Virtual allocator: `VmaVirtualBlock` + virtual alloc/free/stats APIs.
  - Statistics: `VmaStatistics`, `VmaDetailedStatistics`, `VmaBudget`, JSON stats string APIs.
- **Key policy enums/flags**
  - `VmaAllocatorCreateFlagBits`, `VmaMemoryUsage`, `VmaAllocationCreateFlagBits`, pool/defrag/virtual flags.
  - Notable modern path: `VMA_MEMORY_USAGE_AUTO*` + required host access flags.
- **Core decision function in implementation**
  - `FindMemoryPreferences(...)`: maps usage + host access intent + GPU type into required/preferred/not-preferred memory property flags.

### Dependencies
- Hard dependency on Vulkan C headers (`vulkan/vulkan.h`).
- C++ standard library pieces: atomics, mutex/shared_mutex, algorithms, type traits, optional C++20 bit ops.
- Platform-specific alloc/mutex/handle behavior:
  - POSIX/Apple/Android aligned allocation branches.
  - Win32-specific handle export (`vkGetMemoryWin32HandleKHR`, `DuplicateHandle`, `CloseHandle`).
- Optional JSON/stats string path when `VMA_STATS_STRING_ENABLED=1`.

### Integration role
- Vendored third-party allocator used as a low-level memory backend for Vulkan resources.
- Centralizes memory type selection, suballocation, pool management, mapping discipline, and diagnostics.
- In this repo path (`vulkan-validation-layers/.../external/vma`), it is an embedded external dependency, not project-specific business logic.

### Risks / sharp edges
- **Macro configuration drift**: wrong extension/version macros or missing function pointers can silently disable features or fail at runtime.
- **One-definition-rule risk**: `VMA_IMPLEMENTATION` must be compiled in exactly one translation unit.
- **Threading contract risk**: using `VMA_ALLOCATOR_CREATE_EXTERNALLY_SYNCHRONIZED_BIT` without external locking is unsafe.
- **Mapping correctness risk**: API expects allocation-local offsets (not raw `VkDeviceMemory` offsets); misuse can corrupt data.
- **AUTO usage pitfalls**: `VMA_MEMORY_USAGE_AUTO*` requires correct host-access flags for mapped usage.
- **Performance/debug tradeoffs**: debug knobs (`VMA_DEBUG_*`, corruption checks, global mutex) can significantly alter behavior/perf.
- **Chunk is partial**: implementation here ends mid-function (`VmaBlockBufferImageGranularity::AllocPage`), so full allocator algorithms and final behaviors are not yet visible.

### Study notes
- Start from `VmaAllocatorCreateInfo` + `VmaVulkanFunctions` to understand integration requirements.
- Trace `VmaAllocationCreateInfo` → `FindMemoryPreferences` to learn memory type selection heuristics.
- Compare pool/block APIs with virtual allocator APIs to separate “real GPU memory” vs “algorithm-only” usage.
- In later chunks, focus on:
  - `VmaBlockMetadata_*` allocation algorithms (linear/TLSF),
  - `VmaAllocator_T` orchestration,
  - defragmentation move execution,
  - synchronization around block metadata and mapping/binding paths.
