# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/set/ints.go

Source group: `group-037192-5d0b7de54c89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/set/ints.go`

### Purpose
Implements a small, allocation-light integer set for `uint64` values, optimized for low values (`0..63`) while still supporting full `uint64` range.

### Important symbols / configuration
- `type int64s uint64`
  - Bitset-backed set for values `0..63`.
  - `Len()` uses popcount (`bits.OnesCount64`).
  - `Has/Set/Clear(n)` manipulate one bit at position `n`.
- `type Ints struct`
  - `lo int64s`: fast path storage for `<64`.
  - `hi map[uint64]struct{}`: sparse storage for `>=64`.
- `(*Ints).Len()`
  - Returns `lo` cardinality + `len(hi)`.
- `(*Ints).Has/Set/Clear(n)`
  - Branch on `n < 64` to choose bitset vs map path.
  - `Set` lazily allocates `hi`.

### Dependencies
- Standard library only: `math/bits` for efficient bit counting.

### Integration role
- Internal utility (`protobuf/internal/set`) vendored into `runc`.
- Likely used where protobuf internals need fast membership checks on integer IDs/tags with common small-number locality.
- Hybrid design reduces overhead for typical small integers while preserving correctness for large integers.

### Risks / edge cases
- Range contract on `int64s` (`0..63`) is enforced by caller logic in `Ints`; direct `int64s` misuse with `n >= 64` would be invalid.
- Not concurrency-safe (map + mutable bitset without synchronization).
- `Len()` counts unique entries correctly, but map memory may persist after clears (normal Go map behavior).

### Study notes
- Good example of two-tier set design:
  - Dense bitset for hot small domain.
  - Sparse map fallback for unbounded values.
- `struct{}` map values are zero-size markers for membership sets.
- Pointer cast `*(*uint64)(bs)` is a low-level optimization to mutate underlying bitset directly.

