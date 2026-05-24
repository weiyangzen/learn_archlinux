# Research: sources/graphics/vulkan-validation-layers/layers/containers/custom_containers.h

Source group: `group-022007-797223ecc831`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/containers/array_range_map.h`
- **Purpose:** Fixed-capacity, array-backed range map for small keyspaces; alternative `ImplMap` for `range_map` to avoid tree/hash overhead.
- **Important symbols/config:** `array_range_map<Key,T,RangeKey,N,SmallIndex>`, `ranges_` metadata (`valid` ranges + inverted “empty” encoding), `key_values_` storage, `in_use_` lifetime flags, `is_open`, `clear_out_range`, `split`, `overwrite_range`, `erase_range`, custom iterators.
- **Dependencies:** `vvl::range` semantics from `range.h`; `<array>`, placement new/destructor patterns, asserts.
- **Integration role:** Used directly as a compact interval container and as the “small-mode” backend via `SmallRangeMap`.
- **Risks:** Very invariant-heavy; correctness depends on encoded invalid ranges and explicit cache/lifetime updates. Uses type-punning between `pair<key_type,mapped_type>` and `pair<const key_type,mapped_type>` plus manual destruction/placement-new. Debug macro typo appears in snippet (`RANGE_AassertSSERT`) and would break build if present.
- **Study notes:** Read `clear_out_range()` and `erase_impl()` carefully; they encode most boundary/trim behavior.

## `sources/graphics/vulkan-validation-layers/layers/containers/container_utils.h`
- **Purpose:** Small generic container helpers (`Contains`, `Find`, `FindExisting`, append/erase helpers, flag iteration).
- **Important symbols/config:** `vvl::Contains`, `vvl::Find`, `vvl::FindExisting`, `vvl::EraseIf`, vector-only `erase_if`, global `IsValueIn`, `IterateFlags`.
- **Dependencies:** STL algorithms/containers; no project-specific state.
- **Integration role:** Cross-cutting utility header used to reduce repetitive lookup/erase patterns.
- **Risks:** `FindExisting` is assert-guarded only; release builds won’t enforce existence. `IterateFlags` assumes bitwise-shiftable flag type and linear bit-walk cost.
- **Study notes:** `EraseIf` exists because some internal containers don’t support STL erase/remove idioms.

## `sources/graphics/vulkan-validation-layers/layers/containers/custom_containers.h`
- **Purpose:** Centralized aliases to swap hash-map backend (`std::unordered_*` vs `phmap`) and define concurrent map type.
- **Important symbols/config:** `USE_CUSTOM_HASH_MAP`, aliases `vvl::unordered_map`, `vvl::unordered_set`, `vvl::hash`, `vvl::map_entry`, `vvl::concurrent_unordered_map`.
- **Dependencies:** Optional `parallel_hashmap/phmap.h`; always includes Vulkan utility concurrent map wrapper.
- **Integration role:** Indirection layer so the codebase can change hash backend with minimal call-site changes.
- **Risks:** ABI/perf behavior changes with `USE_CUSTOM_HASH_MAP`; iteration order/stability assumptions across backends can bite tests.
- **Study notes:** Check build flags/toolchain configs to know which backend is active in practice.

## `sources/graphics/vulkan-validation-layers/layers/containers/limits.h`
- **Purpose:** Typesafe numeric limit constants and sentinel “no index” values.
- **Important symbols/config:** `kU32Max`, `kU64Max`, `kI32Max`, `kI64Max`, `kI64Min`, `kNoIndex32`, `kNoIndex64`.
- **Dependencies:** `<limits>`, fixed-width integer types.
- **Integration role:** Shared canonical constants to avoid magic values and macro max constants.
- **Risks:** Minimal; sentinel semantics must remain consistent project-wide.
- **Study notes:** `kNoIndex*` are alias-style sentinels, not distinct types.

## `sources/graphics/vulkan-validation-layers/layers/containers/range.h`
- **Purpose:** Core half-open interval type (`[begin,end)`) and related helpers/views/stringifiers.
- **Important symbols/config:** `vvl::range<Index>`, comparison/order ops, intersection `operator&`, `strictly_less/greater`, `range_view`, `string_range*`, global `GetRangeIntersection`.
- **Dependencies:** STL streams/algorithms.
- **Integration role:** Foundational key type for interval-based containers (`range_map`, `array_range_map`).
- **Risks:** `operator<` gives special ordering for invalid ranges (intentional but non-obvious). `GetRangeIntersection` can return invalid ranges (begin > end) when disjoint.
- **Study notes:** Validity (`begin <= end`) and emptiness (`begin == end`) are separate concepts used heavily by container logic.

## `sources/graphics/vulkan-validation-layers/layers/containers/range_map.h`
- **Purpose:** Generic sparse map over non-overlapping non-empty ranges, defaulting to `std::map`.
- **Important symbols/config:** `range_map<Key,T,ImplMap>`, custom `lower_bound/upper_bound` for intersection semantics, `split`, `erase_range_or_touch`, `overwrite_range`, `cached_lower_bound_impl`, `parallel_iterator`, `splice`, `infill_update_range`, `update_range_value`, `consolidate`.
- **Dependencies:** `range.h`, STL map/algorithms/assertions; `RANGE_ASSERT` macro.
- **Integration role:** Main interval map abstraction; supports advanced merge/patch workflows and pluggable backend (`ImplMap`).
- **Risks:** Many APIs assume caller preserves iterator/cache validity (`invalidate` required after mutations). Behavior relies on non-overlap invariants and assert-checked preconditions; release misuse may silently corrupt logic.
- **Study notes:** `cached_lower_bound_impl` + `parallel_iterator` are key for efficient linear traversals over sparse ranges.

## `sources/graphics/vulkan-validation-layers/layers/containers/small_container.h`
- **Purpose:** “Small object optimization” wrapper for unordered map/set-like containers: keep first `N` entries inline, overflow to hash container.
- **Important symbols/config:** `small_container` base, `small_unordered_map`, `small_unordered_set`, helper adapters `value_type_helper_map/set`.
- **Dependencies:** `vvl::unordered_map/set` aliases from `custom_containers.h`.
- **Integration role:** Reduces allocations/hashing for tiny containers common in validation/state tracking paths.
- **Risks:** Inline slots are managed by flags, not full allocator semantics; erasing just clears flags. Map helper uses `const_cast` to assign `pair<const Key,T>::first` in-place, which is subtle and potentially fragile.
- **Study notes:** Iteration order is “inline slots first, then backing hash map”; not equivalent to standard container ordering.

## `sources/graphics/vulkan-validation-layers/layers/containers/small_range_map.h`
- **Purpose:** Runtime “small map optimization” wrapper selecting `array_range_map` (for `limit <= N`) or full `range_map`.
- **Important symbols/config:** `SmallRangeMap<T,N>`, `std::variant<ArrayMap,RangeMap>`, dual-mode iterator wrapper `IteratorImpl`, `UsesArrayMap()`.
- **Dependencies:** `array_range_map.h`, `range_map.h`, `<variant>`.
- **Integration role:** Unified API surface that hides backend choice while keeping fast path for tiny bounded domains.
- **Risks:** API surface is partial compared with full `range_map`; iterator equality compares both internal iterators and depends on mode bookkeeping. Constructor choice is one-time (no automatic migration between backends).
- **Study notes:** Performance-sensitive code can bypass mode checks via `GetArrayMap()/GetRangeMap()` (with correctness responsibility on caller).

## `sources/graphics/vulkan-validation-layers/layers/containers/small_vector.h`
- **Purpose:** `std::vector`-like container with inline capacity `N`, switching to heap storage when exceeded.
- **Important symbols/config:** `small_vector<T,N,SizeType>`, manual lifetime management via `BackingStore` union, `reserve`, `shrink_to_fit`, copy/move ops, `PushBackFrom`, `Resize`.
- **Dependencies:** core STL headers; no allocator abstraction.
- **Integration role:** Avoids heap churn for common small-size vectors in hot paths.
- **Risks:** Manual object lifetime is complex; correctness depends on careful destructor/placement-new balance. `emplace_back` does not perfect-forward args. `Resize` has a branch that can advance `size_` without constructing elements for non-default-constructible `T`.
- **Study notes:** Move semantics assumptions are explicit; unlike `std::vector`, move between containers can invalidate iterators in stronger ways.

## `sources/graphics/vulkan-validation-layers/layers/containers/span.h`
- **Purpose:** C++11-era partial `std::span` substitute (`enumeration`) plus `enumerate` indexed iteration helpers.
- **Important symbols/config:** `enumeration<T,Iterator>`, `IndexedIterator`, `span` alias, `make_span`, `enumerate`.
- **Dependencies:** lightweight STL traits/utilities.
- **Integration role:** Non-owning contiguous views + optional index pairing without requiring modern standard library span support.
- **Risks:** `make_span(T* begin, T* end)` implementation appears self-recursive in snippet (likely bug). Iterator/index behavior for `end()` is pointer-based with index defaulting to 0 (comment acknowledges this quirk).
- **Study notes:** Constructors from iterator pairs assume random-access (`end - start`) and dereferenceable start.

## `sources/graphics/vulkan-validation-layers/layers/containers/tls_guard.h`
- **Purpose:** RAII guard around thread-local optional payload for Validate/Record phase handoff.
- **Important symbols/config:** `TlsGuard<T>`, `TlsGuardPersist`, thread-local `std::optional<T> payload_`, destructor reset logic based on `skip_` and `persist_`.
- **Dependencies:** `<optional>`, thread-local storage semantics.
- **Integration role:** Encodes phase protocol (validate initializes payload; record/post-record consume/persist/reset) for per-thread transient state.
- **Risks:** Strongly order-dependent; assertions enforce protocol mainly in debug. Same `T` on same thread is effectively singleton payload, so re-entrancy/nesting for identical `T` is unsafe.
- **Study notes:** Read lifecycle comments first; constructor choice determines whether payload is preserved across phase boundaries.

