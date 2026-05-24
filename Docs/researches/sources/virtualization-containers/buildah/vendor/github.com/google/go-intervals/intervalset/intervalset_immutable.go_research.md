# Research: sources/virtualization-containers/buildah/vendor/github.com/google/go-intervals/intervalset/intervalset_immutable.go

Source group: `group-027709-8c037b54e500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-intervals/intervalset/intervalset.go`

- **Purpose:** Core mutable interval-set engine for 1D half-open spans (`[start, end)`) with set algebra (`Add`, `Sub`, `Intersect`, containment, iteration, extent).
- **Important symbols/configuration:**
  - `Interval` interface defines required algebra (`Intersect`, `Before`, `Bisect`, `Adjoin`, `Encompass`, `IsZero`).
  - `Set` stores sorted, non-overlapping `[]Interval` plus `intervalFactory` for empty/zero interval construction.
  - `SetInput` abstraction lets both mutable and immutable sets be consumed by ops.
  - Constructors: `NewSet`/`NewSetV1`, `Empty`/`EmptyV1`; V1 introduces explicit `makeZero`.
  - Ordering invariant enforced by `CheckSorted`; many algorithms assume strict sortedness.
  - Search/iteration helpers: `searchLow`, `searchHigh`, `iterator`, `IntervalsBetween`.
  - Async iterator bridge: `mapperToIterator` + cancel function to avoid goroutine leak.
  - Legacy compatibility: `oldBehaviorFactory` returns `nil` zero interval.
- **Dependencies:** Only Go stdlib (`fmt`, `sort`, `strings`) plus same-package types (`ImmutableSet` constructor call).
- **Integration role:** Foundational vendored utility used by higher layers (here via Buildah vendor tree) to represent and transform range sets without exposing implementation details of concrete interval types.
- **Risks/edge cases:**
  - **Panics on invalid input/order** (`NewSet*` via `CheckSorted`; type assertion panic in `intervalMapperToIterator` on internal misuse).
  - **Nil-zero legacy behavior** requires defensive nil checks (`Extent()==nil` paths); mixed semantics across V0/V1 can surprise callers.
  - **Performance:** insertion/subtraction are linear merges over slices; comments note lack of balanced structure.
  - **Concurrency/correctness contract:** assumes `Interval` implementations are immutable and compatible; violating this can corrupt behavior.
  - **Resource safety:** callers must invoke returned `cancel` for iterator adapters to prevent goroutine leaks.
- **Study notes:**
  - `Bisect` is the central primitive for both `Contains` and `Sub`; understanding its exact split semantics is key.
  - `adjoinOrAppend` aggressively merges adjacent spans, preserving normalized representation.
  - `Intersect` is implemented as iterator-based merge of two sorted streams, not brute-force pairwise checks.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-intervals/intervalset/intervalset_immutable.go`

- **Purpose:** Thin immutable wrapper over `Set` that exposes functional-style set operations returning new values.
- **Important symbols/configuration:**
  - `ImmutableSet` contains `set *Set`.
  - Constructors `NewImmutableSet`/`NewImmutableSetV1` mirror mutable API and sorting requirements.
  - Read ops (`String`, `Extent`, `Contains`, `Intervals*`) delegate directly.
  - Algebra ops (`Union`, `Sub`, `Intersect`) copy underlying mutable set first, then mutate copy.
- **Dependencies:** Directly depends on mutable implementation in `intervalset.go`; no extra imports.
- **Integration role:** Provides safer API boundary where callers need set algebra without in-place mutation side effects.
- **Risks/edge cases:**
  - Immutability is shallow with respect to concrete `Interval` objects; if interval instances are mutable externally, guarantees weaken.
  - Same constructor panic behavior and legacy zero-interval semantics as mutable layer.
- **Study notes:**
  - This file intentionally keeps zero algorithmic logic; behavior and complexity are inherited from `Set`.
  - Good entry point for callers wanting deterministic non-mutating operations while reusing the same internals.

