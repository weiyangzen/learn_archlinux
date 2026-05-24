# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/mem/buffer_slice.go

Source group: `group-037735-43cd2c62e4b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/mem/buffer_pool.go`

**Purpose**
- Defines the public `BufferPool` abstraction for reusable `[]byte` storage in gRPC `mem`.
- Wires a process-wide default pool at init time, with test/internal override hooks.

**Important symbols / configuration**
- `type BufferPool interface { Get(int) *[]byte; Put(*[]byte) }`
- `defaultBufferPoolSizeExponents = []uint8{8, 12, 14, 15, 20}` (256B, 4KB, 16KB, 32KB, 1MB tiers).
- `defaultBufferPool` initialized by `NewBinaryTieredBufferPool(...)`.
- `internal.SetDefaultBufferPool` and `internal.SetBufferPoolingThresholdForTesting` are assigned in `init()`.
- Constructors:
  - `NewTieredBufferPool(poolSizes ...int)`
  - `NewBinaryTieredBufferPool(powerOfTwoExponents ...uint8) (BufferPool, error)`
- `NopBufferPool` adapter (`mem.NopBufferPool`) for no-op pooling.

**Dependencies**
- `google.golang.org/grpc/internal` for internal mutation/testing hooks.
- `google.golang.org/grpc/internal/mem` for concrete pool implementations.

**Integration role**
- Acts as public facade over internal pool implementations.
- Establishes shared default pooling behavior used by higher-level buffer APIs in this package.

**Risks**
- `init()` panics if default pool creation fails (startup hard-fail).
- `Put` contract is strict: must return a prefix view of originally acquired buffer; misuse can reduce reuse or break assumptions.
- Global default pool mutation can create test coupling or runtime behavior drift if changed mid-process.

**Study notes**
- Binary tiered pool uses power-of-two exponent inputs, not raw sizes.
- Threshold logic referenced here is implemented in `buffers.go` (`bufferPoolingThreshold`).

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/mem/buffer_slice.go`

**Purpose**
- Provides `BufferSlice` (multi-buffer immutable-by-convention container) and stream-style operations over it.
- Implements read/materialization/write helpers to bridge `Buffer` with `io.Reader`/`io.Writer`.

**Important symbols / configuration**
- `type BufferSlice []Buffer` with core methods: `Len`, `Ref`, `Free`, `CopyTo`, `Materialize`, `MaterializeToBuffer`, `Reader`.
- `readAllBufSize = 32 * 1024` (matches `io.Copy` chunk size intent).
- `type Reader` tracks:
  - `data BufferSlice`
  - unread byte count `len`
  - intra-first-buffer cursor `bufferIdx`
- `Reader` APIs: `Read`, `ReadByte`, `Discard`, `Peek`, `Reset`, `Close`, `Remaining`.
- `NewWriter` + internal `writer` append copied buffers into a target `BufferSlice`.
- `ReadAll(r, pool)` reads entire stream, with `io.WriterTo` fast path.

**Dependencies**
- Standard `io`, `fmt`.
- Package-local `Buffer`, `BufferPool`, `Copy`, `NewBuffer`, `emptyBuffer`.

**Integration role**
- Central glue for moving data between pooled buffer objects and standard Go I/O interfaces.
- Enables incremental freeing: reader frees each buffer as consumed to reduce retained memory.

**Risks**
- Many methods panic if underlying buffers were already freed (`ReadOnlyData`/`Len` pathways).
- `ReadAll` may return `(partialBuffers, err)`; caller must still `Free()` on error to avoid lost reuse.
- `Peek` returns direct slices into underlying buffers; validity ends when reader advances.
- `MaterializeToBuffer` returns shared ref when single-buffer input; ownership semantics depend on refcount discipline.

**Study notes**
- `Reader.Read` and `ReadByte` aggressively reclaim memory via `freeFirstBufferIfEmpty`.
- `ReadAll` expands borrowed buffer to full `cap` before filling, so oversized pool allocations are fully utilized.

---

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/mem/buffers.go`

**Purpose**
- Defines the core `Buffer` interface and primary implementations (ref-counted pooled buffer, `SliceBuffer`, `emptyBuffer`).
- Implements copy/split/read primitives and pooling threshold policy.

**Important symbols / configuration**
- `type Buffer interface`: `ReadOnlyData`, `Ref`, `Free`, `Len`, plus internal `split`/`read`.
- `bufferPoolingThreshold = 1 << 10` (1KB): below/equal bypasses pooled refcount object.
- `IsBelowBufferPoolingThreshold(size int) bool`.
- `bufferObjectPool sync.Pool` for recycling `*buffer` metadata objects.
- `type buffer` fields:
  - `refs atomic.Int32`
  - `data []byte`
  - `rootBuf *buffer` (ownership chain for splits)
  - root-only `origData *[]byte`, `pool BufferPool`
- Constructors/utilities:
  - `NewBuffer(data *[]byte, pool BufferPool) Buffer`
  - `Copy(data []byte, pool BufferPool) Buffer`
  - `ReadUnsafe`, `SplitUnsafe`
- Alternate implementations:
  - `SliceBuffer` (no-op `Ref/Free`)
  - `emptyBuffer`

**Dependencies**
- Standard `fmt`, `sync`, `sync/atomic`.
- Package-local `BufferPool`.

**Integration role**
- Memory-management core used by `BufferSlice`, readers/writers, and pool-facing APIs.
- Balances performance:
  - Small payloads use plain slices (`SliceBuffer`)
  - Larger payloads use pooled ref-counted objects.

**Risks**
- Misuse causes panics: double-free, ref/free after release, split/read freed buffers.
- Not safe for concurrent access to same `Buffer` reference; each goroutine must manage its own ref.
- Threshold behavior can change memory/perf characteristics; test hook in `buffer_pool.go` can modify it.
- `ReadUnsafe`/`SplitUnsafe` are intentionally unsafe abstractions and rely on caller discipline.

**Study notes**
- `NewBuffer` decides pooling by **capacity** (`cap(*data)`), not current length, to preserve reuse of large borrowed buffers.
- Split buffers share root ownership; freeing children decrements root, returning original slice to pool only when root refs reach zero.

