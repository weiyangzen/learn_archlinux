# Research: sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.cpp/chunk-6c31335d1401-00001-of-00002_research.md` |
| 2 | 262144-348197 | `Docs/researches/chunks/sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.cpp/chunk-6c31335d1401-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6c31335d1401-00001-of-00002`

## CHUNK Notes: `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.cpp` (bytes 0–262144)

### Purpose
This chunk contains the core infrastructure of the embedded **D3D12 Memory Allocator** implementation: configuration macros, utility primitives, custom containers, block metadata allocators (linear + TLSF), budgeting/statistics, and much of `AllocatorPimpl` orchestration for committed/placed/heap allocations.

### Key symbols and configuration
- Compile-time config:
  - `D3D12MA_DEFAULT_BLOCK_SIZE` (64 MiB), debug knobs (`D3D12MA_DEBUG_ALIGNMENT`, `D3D12MA_DEBUG_MARGIN`, `D3D12MA_DEBUG_GLOBAL_MUTEX`, `D3D12MA_DEBUG_LOG`).
  - Optional feature gates via interface macros (`__ID3D12Device8_INTERFACE_DEFINED__`, `__ID3D12Device10_INTERFACE_DEFINED__`).
  - Optional forced heap tier: `D3D12MA_FORCE_RESOURCE_HEAP_TIER`.
- Core constants/types:
  - Heap/pool sizing constants (`HEAP_TYPE_COUNT`, `DEFAULT_POOL_MAX_COUNT`, etc.).
  - `ResourceClass`, `Suballocation`, `AllocationRequest`, `CREATE_RESOURCE_PARAMS`.
- Utility APIs:
  - Alignment/bit scan helpers (`AlignUp`, `AlignDown`, `BitScanLSB/MSB`), format helpers (`GetBitsPerPixel`, `CanUseSmallAlignment`).
  - Custom lightweight infra: `Vector`, `List`, `IntrusiveLinkedList`, `PoolAllocator`, `JsonWriter`.

### Main architecture in this chunk
- Abstract metadata layer:
  - `BlockMetadata` defines allocation/free/statistics/json/debug interface for one heap block.
- Implemented metadata algorithms:
  - `BlockMetadata_Linear`: append/ring-buffer/double-stack style allocator with null-slot compaction.
  - `BlockMetadata_TLSF`: two-level segregated free-list allocator for general suballocation.
- Memory objects:
  - `MemoryBlock` wraps `ID3D12Heap`.
  - `NormalBlock` = `MemoryBlock` + `BlockMetadata`.
  - `BlockVector` manages many `NormalBlock`s per heap class/pool, allocation paths, block sorting.
- Allocation registries:
  - `CommittedAllocationList` for committed/heap allocations (intrusive linked list + RW lock).
  - `AllocationObjectAllocator` thread-safe object pool for `Allocation`.
- Global coordinator:
  - `AllocatorPimpl` holds device/adapter interfaces, default pools, custom pools, committed lists, budget tracking, and implements:
    - resource creation (`CreateResource`, `CreateAliasingResource`, placed wrappers),
    - memory allocation (`AllocateMemory`),
    - free paths (`FreeCommittedMemory`, `FreePlacedMemory`, `FreeHeapMemory`),
    - stats/budget JSON report generation (`BuildStatsString`).

### Dependencies
- D3D12/DXGI COM interfaces (`ID3D12Device*`, `IDXGIAdapter*`, optional `IDXGIAdapter3`).
- Windows sync primitives (`SRWLOCK`) or C++ shared mutex on non-Windows.
- Uses allocation callbacks (`ALLOCATION_CALLBACKS`) as global memory customization point.

### Integration role
Within Qt’s third-party D3D12 backend, this file is the allocator engine used to:
- choose committed vs placed allocations,
- suballocate heaps efficiently (linear/TLSF),
- track memory usage/budget,
- expose diagnostic JSON stats/maps for tooling/debugging.

### Risks / sharp edges
- Heavy reliance on `D3D12MA_ASSERT`/`D3D12MA_HEAVY_ASSERT`; many invariants disappear in release builds.
- Complex state machines in `BlockMetadata_Linear` (ring buffer vs double stack) are correctness-sensitive.
- TLSF bookkeeping (`bitmaps`, free-list linking, null block semantics) is high-risk for subtle corruption if invariants break.
- Budget values can be heuristic/fallback when DXGI budget API is unavailable (80% capacity rule).
- Extensive manual memory and pointer manipulation (placement new, intrusive links, pool allocators).

### Study notes for next chunk
- Continue from truncated `AllocatorPimpl::AllocateCommittedResource` body and downstream methods:
  - committed resource creation variants (`CreateCommittedResource2/3` paths),
  - pool registration/unregistration flows,
  - `BlockVector` allocation strategy internals,
  - any defragmentation execution path and public API wrappers.

### Chunk 2: `chunk-6c31335d1401-00002-of-00002`

## `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.cpp` (chunk `...00002-of-00002`)

### Purpose
Implements the allocator’s lower-level execution paths and most of the public API surface: committed/heap allocation, pooled block allocation, defragmentation, virtual allocations, pool management, and COM-style object lifetime handling.

### Important symbols and configuration
- `AllocatorPimpl::AllocateHeap`, `CalcAllocationParams`, `CalcDefaultPoolIndex/Params`
- `BlockVector` (`Allocate`, `AllocatePage`, `AllocateFromBlock`, `CommitAllocationRequest`, `CreateBlock`, `Free`)
- `MemoryBlock`, `NormalBlock`, `CommittedAllocationList`
- `DefragmentationContextPimpl` (`DefragmentPassBegin/End`, `ComputeDefragmentation_*`, `ReallocWithinBlock`)
- `PoolPimpl`, `Pool`, `Allocator`, `Allocation`, `VirtualBlock`
- Feature gates and compile-time branches:
  - `__ID3D12Device4_INTERFACE_DEFINED__`, `__ID3D12Device8_INTERFACE_DEFINED__`, `__ID3D12Device10_INTERFACE_DEFINED__`
  - `D3D12MA_CREATE_NOT_ZEROED_AVAILABLE`
  - `D3D12MA_USE_SMALL_RESOURCE_PLACEMENT_ALIGNMENT`
  - `D3D12MA_DXGI_1_4`
- Strategy/config flags drive behavior heavily:
  - Allocation flags (`COMMITTED`, `NEVER_ALLOCATE`, `CAN_ALIAS`, strategy mask)
  - Pool flags (`POOL_FLAG_ALGORITHM_*`, MSAA committed behavior)
  - Defrag flags (`FAST`, `BALANCED`, `FULL`)

### Dependencies
- Direct3D 12 / DXGI interfaces: `ID3D12Device*`, `ID3D12Heap`, `ID3D12Resource`, protected sessions.
- Internal metadata allocators: `BlockMetadata_TLSF`, `BlockMetadata_Linear`.
- Internal synchronization and utility macros/types: mutex locks, asserts, budget tracker, JSON writer, allocation callbacks.

### Integration role
- This chunk is the core runtime engine behind Qt’s vendored D3D12 allocator:
  - Decides committed vs placed allocations.
  - Manages default/custom pools and per-heap budgeting.
  - Implements defragmentation move planning/execution.
  - Exposes user-facing `Allocator`, `Pool`, `Allocation`, `VirtualBlock` methods that forward to `Pimpl`.
- Budget tracking is updated consistently on block/allocation create/free, tying allocation operations to memory telemetry and limits.

### Risks and edge cases
- Manual lifetime and COM ref-count paths are complex; mismatch can leak or prematurely release resources.
- Defragmentation path mutates allocation ownership (`SwapBlockAllocation`) and depends on caller honoring move operations correctly.
- `UpdateVectorStatistics` divides by `allocCount` / `freeCount` without visible zero guards in this chunk; safety depends on metadata invariants.
- `ComputeDefragmentation_Balanced` tail recursion branch (`!update` -> recurse with `false`) looks suspicious if ever reached from other callers.
- Behavior changes by interface availability (`Device4/8/10`) and flags (e.g., protected sessions unsupported on older interfaces return `E_NOINTERFACE`).

### Study notes
- Read flow in order: `CalcAllocationParams` -> `BlockVector::AllocatePage` -> `CommitAllocationRequest` -> budget updates.
- Defrag understanding: `BeginPass` prepares `m_Moves`; app performs copies/destroys; `EndPass` finalizes ownership/stats.
- Distinguish allocation kinds in `Allocation`:
  - `TYPE_COMMITTED`, `TYPE_PLACED`, `TYPE_HEAP` influence `GetOffset`, `GetHeap`, and free path.
- Public API methods mostly validate inputs + lock + forward; implementation detail lives in `AllocatorPimpl`/`BlockVector`/metadata classes.
