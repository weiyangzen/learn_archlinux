# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/memory/types.go

Source group: `group-032917-e49ec734bf44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/memory/pool.go`

- **Purpose**
  - Implements `PoolAllocator`, a fixed-class region allocator for contiguous memory, using a buddy-like tree strategy (here **4-way splitting**, not binary).
  - Designed around PMem-style bounds: classes from **1 MiB** to **4 GiB** (`memoryClassNumber = 7`).

- **Important symbols/config**
  - `GetMemoryClassType(size)` maps requested bytes to the smallest class that fits (2-bit growth steps => x4 per class).
  - `GetMemoryClassSize(class)` returns `1 MiB << (2*class)`, validates class range.
  - `PoolAllocator.pools [7]*memoryPool`: one pool per class, each with `free`/`busy` maps keyed by offset.
  - `NewPoolMemoryAllocator()` seeds allocator with one free region at offset `0`, class `6` (4 GiB).
  - `split()` recursively expands lower class availability by splitting one larger region into 4 children.
  - `merge()` recursively coalesces 4 free siblings back to parent when possible.

- **Dependencies**
  - External: `github.com/pkg/errors` (`errors.New`, `errors.Is`).
  - Internal coupling: depends on `classType`, `MappedRegion`, `Allocator`, `ErrNotEnoughSpace`, `ErrNotAllocated` from `types.go`.

- **Integration role**
  - Core allocator implementation behind the `Allocator` interface.
  - Provides offset-based region management likely used by higher layers that map and release memory-backed device regions.

- **Risks / caveats**
  - **No synchronization**: not safe for concurrent `Allocate`/`Release` without external locking.
  - `GetMemoryClassType` intentionally skips validity checks; `size==0` underflows internally and later resolves as invalid class in `Allocate`.
  - `region.Size()` panics if class is invalid (assumes internal invariants hold).
  - `findNextOffset` scans maps linearly to find smallest offset; could become a hotspot with many fragments.
  - Merge behavior returns/ignores `ErrEarlyMerge` on release (expected partial-free state), so coalescing is opportunistic.

- **Study notes**
  - Mental model: a 4-ary allocation tree over `[0, 4GiB)`.
  - Allocation path: classify size -> find free at/above class -> split down if needed -> move free→busy.
  - Release path: move busy→free -> attempt upward merges only when all 4 siblings are free.

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/memory/types.go`

- **Purpose**
  - Defines allocator-facing types and constants shared by memory allocator implementations.

- **Important symbols/config**
  - `type classType uint32`: class index type.
  - Constants: `MiB`, `GiB`.
  - Errors: `ErrNotEnoughSpace`, `ErrNotAllocated`.
  - Interfaces:
    - `MappedRegion` (`Offset()`, `Size()`, `Type()`).
    - `Allocator` (`Allocate(uint64)`, `Release(MappedRegion)`).

- **Dependencies**
  - External: `github.com/pkg/errors` for sentinel errors.

- **Integration role**
  - Contract layer: decouples callers from concrete allocator (`PoolAllocator` in `pool.go`).
  - Standardizes how region metadata (offset/size/class) is surfaced.

- **Risks / caveats**
  - Minimal by design; correctness depends on implementers honoring interface invariants (valid class/size consistency).

- **Study notes**
  - This file is the abstraction boundary; `pool.go` is one concrete policy implementation behind it.

