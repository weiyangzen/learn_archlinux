# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/mem/buffer_pool.go

Source group: `group-034447-b857842156f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/mem/buffer_pool.go`

### Purpose
Implements gRPC-internal byte-slice pooling strategies to reduce allocations and GC pressure:
- `BinaryTieredBufferPool`: O(1) tier lookup using power-of-two capacity classes.
- `TieredBufferPool`: older/simpler tiered pool using sorted size search.
- `simpleBufferPool`: generic `sync.Pool` wrapper with page-rounded allocations.
- `sizedBufferPool`: fixed-capacity pool for a specific tier.
- `NopBufferPool`: no-op fallback that always allocates.

### Important Symbols / Configuration
- `goPageSize = 4 * 1024`: page-aligned capacity rounding basis in `simpleBufferPool`.
- `uintSize = bits.UintSize`: variable (not const) to allow test mocking of word-size behavior.
- `bufferPool` interface: internal `Get(int) *[]byte` / `Put(*[]byte`), copied to avoid circular deps.
- `NewBinaryTieredBufferPool(...)` vs `NewDirtyBinaryTieredBufferPool(...)`: zeroed vs dirty reuse behavior.
- `newBinaryTiered(...)`:
  - sorts/compacts exponent list,
  - validates max exponent (`uintSize - 2`),
  - precomputes:
    - `exponentToNextLargestPoolMap` (for `Get`),
    - `exponentToPreviousLargestPoolMap` (for `Put`).
- `poolForGet` uses `bits.Len(size-1)` to choose smallest fitting power-of-two tier.
- `poolForPut` uses `bits.Len(cap)-1` to choose largest tier not exceeding capacity.

### Dependencies
- Stdlib only: `fmt`, `math/bits`, `slices`, `sort`, `sync`.
- No external runtime deps besides Go’s allocator and `sync.Pool` behavior.

### Integration Role
- Vendored in Moby under gRPC internal memory utilities.
- Sits on hot data-path for networking/RPC buffering where frequent `[]byte` reuse matters.
- Exposes constructors for callers choosing security/correctness vs performance tradeoff (`shouldZero` true/false).

### Risks / Edge Cases
- `NewBinaryTieredBufferPool` errors if exponent exceeds architecture-supported slice size.
- `sizedBufferPool` can panic on oversize `Get` if misused directly; safe when routed by tier managers.
- `Put` routing is capacity-based; incorrect caller behavior (not returning original buffer prefix) can degrade reuse.
- Dirty pools (`shouldZero: false`) may leak prior contents across reuse if callers assume zeroed memory.
- `simpleBufferPool` keeps too-small pulled buffers by putting them back; may retain suboptimal objects in pool mix.
- `NopBufferPool` path for zero/small-out-of-tier buffers drops reuse intentionally.

### Study Notes
- Good example of precomputed lookup tables to remove per-call binary search in allocator-adjacent code.
- Clear separation between selection policy (`BinaryTieredBufferPool`) and storage policy (`sizedBufferPool`/`simpleBufferPool`).
- Comments document bit math well; useful reference for `bits.Len` boundary handling (`size-1` trick for exact powers of two).

