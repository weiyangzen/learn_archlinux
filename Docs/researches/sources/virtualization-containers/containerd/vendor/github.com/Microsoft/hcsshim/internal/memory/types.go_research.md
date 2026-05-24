# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/memory/types.go

Source group: `group-028670-c489f368363d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/memory/pool.go`

**Purpose**
Implements a fixed-class memory allocator (`PoolAllocator`) for contiguous mapped memory, using a 4-way buddy-style split/merge strategy across 7 size classes (1 MiB to 4 GiB).

**Important symbols/configuration**
- `minimumClassSize`, `maximumClassSize`, `memoryClassNumber`: define class ladder: `1 MiB * 4^class`, classes `0..6`.
- `GetMemoryClassType(size)`: maps requested bytes to smallest fitting class (round-up behavior via `(s-1)>>20` then base-4 shifts).
- `GetMemoryClassSize(class)`: returns actual class byte size, with validation.
- `region`: allocation unit with `parent`, `class`, `offset`.
- `memoryPool`: per-class free/busy maps keyed by offset.
- `PoolAllocator.pools [7]*memoryPool`: sparse per-class pool table.
- Core operations:
  - `Allocate(size)`: find smallest-offset free block, split larger classes when needed, mark busy.
  - `Release(reg)`: mark free and attempt upward merge.
  - `split(class)`: recursively ensure a larger block exists, allocate it, split into 4 children.
  - `merge(parent)`: merges when all 4 children in lower class are free.
  - `markBusy` / `markFree`: move entries between free/busy maps.

**Dependencies**
- External: `github.com/pkg/errors` for sentinel errors and `errors.Is`.
- Internal: types/errors/constants from `types.go` (`classType`, `MiB`, `GiB`, `MappedRegion`, `Allocator`, `ErrNotEnoughSpace`, `ErrNotAllocated`).

**Integration role**
This is the concrete `Allocator` used by hcsshim internals to manage virtual/PMem-like address space slices without per-byte bookkeeping. It provides deterministic offsets and coarse classes suitable for device-region mapping workflows.

**Risks / edge cases**
- Not concurrency-safe; maps and pool state require external synchronization.
- `GetMemoryClassType` intentionally skips validity checks; `Allocate` enforces upper bound afterward.
- `region.Size()` panics on invalid class (should not happen if allocator invariants hold).
- `Release` assumes `reg.Type()` index is valid; malformed external `MappedRegion` could panic via out-of-range array access.
- Merge only happens when all four siblings are free; partial frees can leave fragmentation.
- Initial state is one 4 GiB block at offset `0`; capacity is fixed by design.

**Study notes**
- This is a quaternary buddy allocator variant (split factor 4, not 2).
- “Best” fit policy here is minimal offset among eligible class pools, not minimal fragmentation score.
- Parent pointers are crucial: merge walks upward from released node ancestry.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/memory/types.go`

**Purpose**
Defines shared memory-allocation types, constants, and interface contracts used by allocator implementations in this package.

**Important symbols/configuration**
- `type classType uint32`: internal size-class identifier.
- `MiB`, `GiB`: byte-size constants used by class sizing logic.
- Errors:
  - `ErrNotEnoughSpace`
  - `ErrNotAllocated`
- Interfaces:
  - `MappedRegion`: `Offset()`, `Size()`, `Type()`.
  - `Allocator`: `Allocate(uint64)`, `Release(MappedRegion)`.

**Dependencies**
- External: `github.com/pkg/errors` for sentinel error construction.

**Integration role**
Serves as the package contract layer: callers can depend on `Allocator`/`MappedRegion` without knowing pool internals, while implementations (`pool.go`) satisfy these interfaces.

**Risks / edge cases**
- `classType` is unexported, so external packages cannot construct fully custom compatible region types easily; this is likely intentional encapsulation.
- Interface does not define thread-safety guarantees; callers must infer from concrete implementation behavior.

**Study notes**
- Keep this file in mind as the API boundary: behavior details live in concrete allocator files, but error semantics and method signatures are anchored here.

