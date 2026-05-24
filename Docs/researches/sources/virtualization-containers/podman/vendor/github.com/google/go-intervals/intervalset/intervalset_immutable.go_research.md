# Research: sources/virtualization-containers/podman/vendor/github.com/google/go-intervals/intervalset/intervalset_immutable.go

Source group: `group-035275-28ab75b7edac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/google/go-intervals/intervalset/intervalset.go`

- **Purpose**
  - Core mutable interval-set engine for 1D span arithmetic (union/add, subtraction, intersection, containment, bounded iteration).
  - Uses half-open semantics implied by comments: intervals are `[start, end)`.

- **Important symbols / configuration**
  - `Interval` interface: contract for all interval math (`Intersect`, `Before`, `Bisect`, `Adjoin`, `Encompass`, `IsZero`).
  - `Set`:
    - `intervals []Interval`: expected sorted, non-overlapping (enforced/maintained by logic).
    - `factory intervalFactory`: builds zero interval for empty-extent cases.
  - `SetInput`: common read-only interface for `Set`/`ImmutableSet` interop.
  - Constructors:
    - `NewSet` / `NewSetV1`, `Empty` / `EmptyV1`.
    - V1 variants require `makeZero`, reflecting migration away from nil-zero behavior.
  - Core mutating ops:
    - `Add` (via `insert`), `Sub`, `Intersect`.
    - `Contains`, `Extent`, `IntervalsBetween`, `Intervals`, `AllIntervals`.
  - Iteration internals:
    - Binary-search helpers `searchLow`/`searchHigh`.
    - `mapperToIterator` + `intervalMapperToIterator` wrap callbacks into iterators using goroutines/channels; requires `cancel()` to avoid leaks.
  - Legacy compatibility:
    - `oldBehaviorFactory` returns `nil` zero interval; retained for pre-v1 behavior.

- **Dependencies**
  - Standard library only: `fmt`, `sort`, `strings`.
  - No direct Podman-specific imports; pure vendored utility package.

- **Integration role**
  - Provides reusable interval algebra for any higher-level component needing range set operations.
  - `SetInput` allows mutable and immutable sets to be consumed uniformly by arithmetic functions.

- **Risks / sharp edges**
  - Panics:
    - `NewSetV1` panics on unsorted input (`CheckSorted`).
    - `Interval` implementations may panic on incompatible interval types.
    - Internal panic if iterator type assertion fails (should only happen on internal misuse).
  - Performance:
    - `insert` is O(n) due to slice rebuild; lookup uses O(log n) search.
  - Concurrency:
    - No synchronization; not thread-safe for concurrent mutation/read.
  - Correctness depends heavily on `Interval` implementation quality (`Before` ordering, `Bisect` correctness, zero semantics).
  - Legacy `nil` extent handling is defensive but can hide mismatched zero-interval conventions across callers.

- **Study notes**
  - Read `Sub` and `intersectionIterator` carefully: both implement sweep-style two-stream interval processing.
  - `adjoinOrAppend` is key normalization hook (merges adjacent intervals).
  - Factory-based zero interval design is central to generic behavior across interval types.

---

### `sources/virtualization-containers/podman/vendor/github.com/google/go-intervals/intervalset/intervalset_immutable.go`

- **Purpose**
  - Thin immutable facade over `Set`, exposing functional-style operations (`Union`, `Sub`, `Intersect`) that return new sets.

- **Important symbols / configuration**
  - `ImmutableSet{ set *Set }`: composition, not separate storage model.
  - Constructors:
    - `NewImmutableSet` (legacy nil-zero behavior).
    - `NewImmutableSetV1` (explicit `makeZero`).
  - Read methods delegate directly: `String`, `Extent`, `Contains`, `IntervalsBetween`, `Intervals`.
  - “Immutable” operations clone first via `s.set.Copy()` then mutate clone.

- **Dependencies**
  - Same package only; no extra imports.

- **Integration role**
  - Provides safer API for callers wanting set algebra without in-place mutation.
  - Implements `SetInput`, so it interoperates with mutable `Set` operations.

- **Risks / sharp edges**
  - Immutability is shallow:
    - Underlying `Interval` objects are assumed non-mutable by contract; if violated externally, immutability can be broken.
  - Constructor does not deep-copy interval elements; caller ownership discipline is required.
  - Inherits all ordering/type assumptions and panic behavior from `Set`.

- **Study notes**
  - This file is mostly API ergonomics; real algorithmic behavior lives in `intervalset.go`.
  - For behavior analysis, treat each immutable method as `copy + mutable-op`.

