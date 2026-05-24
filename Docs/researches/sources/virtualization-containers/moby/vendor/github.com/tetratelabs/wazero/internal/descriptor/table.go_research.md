# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/descriptor/table.go

Source group: `group-033994-07444f85164f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/descriptor/table.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/descriptor/table.go)

**Purpose**
- Implements a generic descriptor table `Table[Key ~int32, Item any]` mapping small integer-like keys to items.
- Optimized for dense memory layout and fast lookup; insertion does more work to find first free slot.
- Explicitly treats negative keys as invalid (POSIX-like fd semantics).

**Important symbols / behavior**
- `masks []uint64`: occupancy bitmap, 64 descriptors per mask entry.
- `items []Item`: flat storage aligned to bitmap slots.
- `Insert(item)`: finds first zero bit (`bits.TrailingZeros64(^mask)`), writes item, sets bit; grows by one mask block (64 items) when full.
- `InsertAt(item, key)`: force-inserts at exact key, grows as needed, does not reject overwrite of occupied slot.
- `Lookup(key)`: validates key, bounds-checks, checks occupancy bit before returning item.
- `Delete(key)`: clears occupancy bit and zeroes stored item.
- `Range(f)`: iterates all set slots, stops early if callback returns `false`.
- `Len()`: recomputes count via `bits.OnesCount64` over all masks (`O(#masks)`).
- `Reset()`: `clear`s slices but keeps allocated capacity.

**Dependencies**
- `math/bits`: bit population count and trailing-zero scan.
- `slices.Grow`: amortized growth without manual capacity math.
- No external package dependencies beyond stdlib.

**Integration role**
- Core low-level allocator/lookup table for descriptor-like IDs inside wazero internals.
- Provides predictable lookup path for frequent descriptor access in runtime subsystems (e.g., fd/resource tables).

**Risks / edge cases**
- Not concurrency-safe; callers must synchronize externally.
- `InsertAt` can silently replace an existing entry at the same key.
- `Len()` is linear, so repeated calls in hot paths may be costly.
- `Reset()` does not release memory; large peak allocations remain reserved.
- Very large key-space growth could become memory-amplification risk if misused.

**Study notes**
- Design pattern: bitmap occupancy + flat array gives high cache locality and low per-entry overhead.
- Growth unit is fixed at 64, matching bitmap word size.
- Negative-key handling is deliberate API contract across `Lookup`, `Delete`, `InsertAt`.

