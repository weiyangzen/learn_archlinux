# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/mem/buffer_pool.go

Source group: `group-037718-1a79dffcacd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/mem/buffer_pool.go`

### Purpose
Implements reusable byte-slice pooling strategies for gRPC internals, with emphasis on reducing allocations and controlling buffer sizing behavior. It provides multiple pool types, including power-of-two tiered pools and simpler fallback pools.

### Important symbols and configuration
- `bufferPool` (internal interface): common `Get(int) *[]byte` / `Put(*[]byte)` contract to avoid circular deps.
- `BinaryTieredBufferPool`:
  - Fast O(1) tier lookup using precomputed maps:
    - `exponentToNextLargestPoolMap` for `Get`
    - `exponentToPreviousLargestPoolMap` for `Put`
  - `NewBinaryTieredBufferPool(...)`: zeroes buffers before reuse.
  - `NewDirtyBinaryTieredBufferPool(...)`: skips zeroing for speed.
  - `maxPoolCap`: max tier capacity shortcut.
- `newBinaryTiered(...)`:
  - Sorts/compacts exponents.
  - Validates against `maxExponent := bits.UintSize - 2` (allocation feasibility bound).
  - Builds exact and gap-filled exponent maps.
- `sizedBufferPool`:
  - Fixed-capacity-oriented `sync.Pool` bucket (`defaultSize`).
  - `Put` drops too-small buffers to prevent future out-of-bounds behavior.
  - Optional zeroing via `shouldZero`.
- `TieredBufferPool`:
  - Older/general tiering based on arbitrary sorted sizes and `sort.Search` (O(log n)).
- `simpleBufferPool`:
  - Generic fallback pool.
  - If allocation needed, rounds capacity to page boundary (`goPageSize = 4KiB`) to reduce realloc churn.
- `NopBufferPool`:
  - No reuse; always allocates on `Get`, ignores `Put`.

### Dependencies
- `sync.Pool` for object reuse.
- `math/bits` for exponent/bit-length math.
- `slices` for sort/compact/repeat (Go 1.21+ APIs).
- `sort` for legacy tier search and integer sorting.
- `fmt` for constructor validation errors.

### Integration role
This file is the core memory-reuse layer for internal gRPC buffer handling (vendored inside skopeo). Other components can pick:
- predictable power-of-two buckets (`BinaryTieredBufferPool`),
- custom-size buckets (`TieredBufferPool`),
- or generic fallback pooling (`simpleBufferPool`).

The design allows per-call-size pooling decisions while preserving full-capacity reuse on `Put`.

### Risks and edge cases
- Zeroing cost: `shouldZero=true` clears entire capacity (`clear(b[:cap(b)])`), which can be expensive for large buffers.
- Dirty mode (`NewDirtyBinaryTieredBufferPool`) may leak prior contents if callers assume zeroed memory.
- `sizedBufferPool` only guards lower bound (`cap < defaultSize`); oversized buffers can enter pool and increase memory retention.
- `simpleBufferPool` may similarly retain large buffers depending on workload/pool churn.
- Correctness depends on callers returning prefixes of original buffers (documented contract); misuse can reduce reuse quality.

### Study notes
- Nice contrast:
  - `BinaryTieredBufferPool`: precomputed O(1) routing.
  - `TieredBufferPool`: `sort.Search` O(log n) routing.
- `poolForGet`: uses `bits.Len(size-1)` to implement ceil-to-power-of-two bucket selection.
- `poolForPut`: uses `bits.Len(cap)-1` to implement floor-to-power-of-two bucket selection.
- The `maxExponent = bits.UintSize - 2` constraint is a subtle guard against impossible slice sizes across 32/64-bit targets.

