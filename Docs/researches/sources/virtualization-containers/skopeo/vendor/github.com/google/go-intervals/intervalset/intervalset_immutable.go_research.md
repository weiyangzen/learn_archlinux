# Research: sources/virtualization-containers/skopeo/vendor/github.com/google/go-intervals/intervalset/intervalset_immutable.go

Source group: `group-037313-d31e7974b0bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/google/go-intervals/intervalset/intervalset.go`

**Purpose**
- Core mutable interval-set implementation for half-open intervals (`[start, end)`), with set operations: union (`Add`), subtraction (`Sub`), intersection (`Intersect`), containment checks, and iteration APIs.

**Important symbols / configuration**
- `type Interval`: required interval algebra contract (`Intersect`, `Before`, `IsZero`, `Bisect`, `Adjoin`, `Encompass`).
- `type Set`: stores sorted, non-overlapping intervals plus an `intervalFactory` for zero-value interval construction.
- `NewSet`/`NewSetV1`, `Empty`/`EmptyV1`: compatibility path from legacy nil-zero behavior to explicit `makeZero` factory semantics.
- `CheckSorted`: enforces strict ordering (`interval[i].Before(interval[i+1])`), panics on constructor misuse.
- `adjoinOrAppend`: normalization helper to merge exactly adjacent intervals.
- Iterator/search utilities: `searchLow`, `searchHigh`, `iterator`, `IntervalsBetween`, `setIntervalIterator`.
- Mapper-to-iterator bridge: `mapperToIterator`, `intervalMapperToIterator` (goroutine-backed).

**Dependencies**
- Standard library only: `fmt`, `sort`, `strings`.
- Depends heavily on correctness of caller-provided `Interval` implementations.

**Integration role**
- Shared vendor utility underpinning interval math in higher-level components.
- `SetInput` abstraction allows operations between mutable `Set` and `ImmutableSet` without duplicate algorithms.

**Risks / caveats**
- Constructor panics for unsorted input.
- `Interval.Intersect` may panic for incompatible interval types (per interface contract).
- Correctness depends on intervals remaining immutable after insertion; mutation breaks invariants.
- Performance: insertion is `O(n)` after `O(log n)` search; `IntervalsBetween` has TODO for better high-end bound search.
- Goroutine leak risk exists if iterator `cancel` is not called; internal call sites mostly `defer cancel()` correctly.
- Legacy nil-zero behavior (`oldBehaviorFactory`) remains for compatibility and requires nil-extent guards.

**Study notes**
- Core algorithms are bisection-based (`Bisect`) rather than endpoint arithmetic, making behavior generic across interval types.
- `Sub` and `Intersect` are sweep-style traversals over ordered intervals.
- Extent nil-handling references known upstream issue (`go-intervals` issue #6).

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/google/go-intervals/intervalset/intervalset_immutable.go`

**Purpose**
- Immutable facade over `Set`, exposing persistent-style set operations (`Union`, `Sub`, `Intersect`) by copy-on-write.

**Important symbols / configuration**
- `type ImmutableSet struct { set *Set }`: thin wrapper.
- `NewImmutableSet`/`NewImmutableSetV1`: same sorted-input and zero-factory semantics as mutable set constructors.
- Read-only delegates: `String`, `Extent`, `Contains`, `IntervalsBetween`, `Intervals`.
- Transforming ops allocate from `s.set.Copy()` then mutate copy, returning new `ImmutableSet`.

**Dependencies**
- Internal dependency on mutable `Set` implementation; no extra external imports.

**Integration role**
- Provides safer API where callers need set algebra without in-place mutation.
- Reuses `SetInput` compatibility so mutable/immutable sets interoperate in operations.

**Risks / caveats**
- “Immutable” is structural only; if `Interval` objects themselves are mutable and shared, deep immutability is not guaranteed.
- Constructors still panic on unsorted intervals via underlying `NewSetV1`.

**Study notes**
- This file intentionally avoids reimplementing algorithms; all correctness/performance traits come from `intervalset.go`.
- Useful to treat as API boundary: mutable internals, immutable semantics at call site.

