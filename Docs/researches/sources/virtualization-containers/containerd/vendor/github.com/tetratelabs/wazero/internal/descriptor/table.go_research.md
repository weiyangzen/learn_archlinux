# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/descriptor/table.go

Source group: `group-028989-81d2b6c6229f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/descriptor/table.go`

**Purpose**
- Implements a generic descriptor table `Table[Key ~int32, Item any]` for dense mapping from non-negative 32-bit descriptor IDs to items.
- Optimized for fast lookup and memory density; accepts higher insertion-time work.

**Important symbols / behavior**
- `masks []uint64`: occupancy bitmap, 64 descriptors per word.
- `items []Item`: parallel storage indexed directly by descriptor value.
- `Len()`: counts set bits across `masks` (`O(number_of_masks)`).
- `grow(n)`: expands capacity by `n` bitmap words (`n*64` items).
- `Insert(item)`: first-fit scan for free bit via `bits.TrailingZeros64(^mask)`; grows by one word when full.
- `Lookup(key)`: rejects negative keys; validates bounds and occupancy bit before returning.
- `InsertAt(item, key)`: force-inserts at explicit descriptor, growing as needed; rejects negative key.
- `Delete(key)`: clears occupancy bit and zeroes stored item.
- `Range(f)`: iterates occupied entries in key order, early-exit on `false`.
- `Reset()`: `clear` on masks/items (length unchanged, contents zeroed).

**Dependencies**
- `math/bits`: bit counting and free-slot discovery.
- `slices`: `slices.Grow` for capacity-efficient growth.
- No external runtime/syscall coupling in this file; pure in-memory structure.

**Integration role**
- Internal vendored utility for wazero/containerd descriptor-like resources (FD-style semantics).
- Negative-key handling intentionally mirrors POSIX-style invalid descriptor behavior.
- Designed as a foundational primitive likely used by higher-level resource tables needing high lookup frequency.

**Risks / edge considerations**
- `Len()` is not cached; repeated calls can be expensive on large tables.
- `Insert()` linear scan over mask words can degrade when table is large and near-full.
- `InsertAt()` overwrites existing slot without collision check; caller must manage replacement semantics.
- `Reset()` does not shrink slices; memory remains allocated.
- Generic `Item` zeroing in `Delete()` may have non-trivial cost for large structs.

**Study notes**
- Key design pattern: bitmap occupancy + flat array yields constant-time lookup and compact metadata.
- Useful to compare with sparse map implementations for adversarial descriptor distributions.
- Comment notes potential SIMD optimization for insertion scan (future performance direction).

