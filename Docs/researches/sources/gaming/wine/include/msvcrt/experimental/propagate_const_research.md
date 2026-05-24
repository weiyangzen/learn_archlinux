# Research: sources/gaming/wine/include/msvcrt/experimental/propagate_const

Source group: `group-019996-929f839c4a8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/__config`
- **Purpose:** Central config/macro layer for all `std::experimental` headers in this tree.
- **Important symbols/configuration:** Namespace macros (`_LIBCPP_BEGIN_NAMESPACE_LFTS`, `_LFTS_V2`, PMR, coroutines, filesystem, SIMD ABI) and aliases (`_VSTD_LFTS`, `_VSTD_CORO`); `_LIBCPP_NATIVE_SIMD_WIDTH_IN_BYTES` set to `32` with `__AVX__`, else `16`.
- **Dependencies:** Pulls base libc++ config via `<__config>`.
- **Integration role:** Normalizes namespace versioning and feature partitioning across all experimental headers.
- **Risks:** Hardcoded SIMD width is coarse (AVX vs non-AVX only); namespace macro misuse would break ABI/layout expectations.
- **Study notes:** Treat this as the “root contract” for experimental namespace/ABI naming.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/__memory`
- **Purpose:** LFTS allocator-construction helper traits used by PMR allocator logic.
- **Important symbols/configuration:** `__lfts_uses_allocator`, `__lfts_uses_alloc_ctor`, `__lfts_user_alloc_construct`; `erased_type` accepted as allocator type marker.
- **Dependencies:** `<experimental/__config>`, `<experimental/utility>`, `<__functional_base>`, `<type_traits>`.
- **Integration role:** Backend helper for `polymorphic_allocator::construct` in `experimental/memory_resource`.
- **Risks:** Relies on libc++ internal traits (`__has_allocator_type`, `__user_alloc_construct_impl`); static assertion fires for malformed uses-allocator constructors.
- **Study notes:** Key bridge between allocator-aware object construction rules and PMR runtime allocator storage.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/algorithm`
- **Purpose:** Adds experimental `search(first,last,searcher)` overload.
- **Important symbols/configuration:** Single function template returning `__s(__f,__l).first`.
- **Dependencies:** `<algorithm>`, `<type_traits>`, libc++ debug/macro wrappers.
- **Integration role:** Thin TS compatibility shim for searcher-based search.
- **Risks:** Assumes searcher callable returns pair-like with `.first`; no extra concept checks here.
- **Study notes:** Minimal wrapper, behavior delegated entirely to searcher object.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/coroutine`
- **Purpose:** Experimental coroutine TS surface (`coroutine_traits`, `coroutine_handle`, awaitables).
- **Important symbols/configuration:** `coroutine_handle<void>` + typed specialization, `from_address`/`from_promise`, `suspend_never`, `suspend_always`, optional `noop_coroutine`.
- **Dependencies:** `<new>`, `<type_traits>`, `<functional>`, `<memory>`, compiler builtins (`__builtin_coro_*`).
- **Integration role:** Exposes low-level coroutine control API and `std::hash` specialization for handles.
- **Risks:** Internal suspension check is placeholder (`__is_suspended` only tests non-null); many operations assert-only preconditions; builtin/compiler support gates behavior.
- **Study notes:** Good file for ABI/runtime boundary review because it directly wraps compiler coroutine intrinsics.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/deque`
- **Purpose:** PMR alias for `std::deque`.
- **Important symbols/configuration:** `pmr::deque<T> = std::deque<T, polymorphic_allocator<T>>`.
- **Dependencies:** `<deque>`, `<experimental/memory_resource>`.
- **Integration role:** Gives allocator-polymorphic container in experimental PMR namespace.
- **Risks:** No custom behavior; correctness depends on `polymorphic_allocator`.
- **Study notes:** Pattern repeated in list/vector/etc alias headers.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/filesystem`
- **Purpose:** Experimental filesystem namespace bridge.
- **Important symbols/configuration:** Defines `__cpp_lib_experimental_filesystem 201406`; imports `using namespace _VSTD_FS` into `std::experimental::filesystem::v1`.
- **Dependencies:** `<filesystem>`, experimental config macros.
- **Integration role:** Re-exports libc++ filesystem into TS namespace.
- **Risks:** `using namespace` can widen visible API; gated out for C++03.
- **Study notes:** This is a namespace adapter, not an independent filesystem implementation.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/forward_list`
- **Purpose:** PMR alias for `std::forward_list`.
- **Important symbols/configuration:** `pmr::forward_list<T>`.
- **Dependencies:** `<forward_list>`, `<experimental/memory_resource>`.
- **Integration role:** Experimental PMR container surface.
- **Risks:** No local logic.
- **Study notes:** Alias-only header.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/functional`
- **Purpose:** Experimental searcher utilities (`default_searcher`, Boyer-Moore, Boyer-Moore-Horspool).
- **Important symbols/configuration:** `default_searcher`, `boyer_moore_searcher`, `boyer_moore_horspool_searcher`, factories `make_*`.
- **Dependencies:** `<functional>`, `<algorithm>`, `<vector>`, `<array>`, `<unordered_map>`, `<type_traits>`.
- **Integration role:** Supplies C++17-era searcher machinery under LFTS namespace.
- **Risks:** `_BMSkipTable` array specialization uses `numeric_limits<...>::max()` size (likely off-by-one for full byte range); heavy preprocessing/storage cost for long patterns; static asserts enforce corpus/pattern value-type match.
- **Study notes:** Most algorithmically dense header in this group besides SIMD/PMR core.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/iterator`
- **Purpose:** Implements `ostream_joiner` and `make_ostream_joiner` (fundamentals_v2).
- **Important symbols/configuration:** `ostream_joiner` stores stream pointer, delimiter, first-element flag.
- **Dependencies:** `<iterator>`, type traits/macros from config.
- **Integration role:** TS output-iterator utility for delimiter-separated streaming.
- **Risks:** Delimiter copied/stored by value; no runtime stream validity checks.
- **Study notes:** Small standalone utility; useful for output pipelines with STL algorithms.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/list`
- **Purpose:** PMR alias for `std::list`.
- **Important symbols/configuration:** `pmr::list<T>`.
- **Dependencies:** `<list>`, `<experimental/memory_resource>`.
- **Integration role:** Experimental PMR container facade.
- **Risks:** No local logic.
- **Study notes:** Alias-only.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/map`
- **Purpose:** PMR aliases for ordered maps.
- **Important symbols/configuration:** `pmr::map<Key,Value,Compare>`, `pmr::multimap<...>` using allocator for `pair<const Key,Value>`.
- **Dependencies:** `<map>`, `<experimental/memory_resource>`.
- **Integration role:** PMR versioned map types.
- **Risks:** No local logic.
- **Study notes:** Follows allocator alias pattern exactly.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/memory_resource`
- **Purpose:** Core PMR implementation (`memory_resource`, `polymorphic_allocator`, `resource_adaptor`).
- **Important symbols/configuration:** Virtual `memory_resource` API; global resource getters/setter declarations; allocator construct overload set (including piecewise pair construction); `__resource_adaptor_imp` bridging allocators to resources.
- **Dependencies:** `<experimental/__memory>` helper traits, `<memory>`, `<__tuple>`, `<limits>`, `<new>`, `<type_traits>`, `<utility>`, `<cstdlib>`.
- **Integration role:** Foundational runtime allocator layer used by all `experimental::pmr::*` aliases.
- **Risks:** `resource_adaptor` ignores requested alignment parameter and rounds to `_MaxAlign`; default-resource functions are declared here but defined elsewhere; dynamic_cast in equality implies RTTI dependency assumptions.
- **Study notes:** Primary file to understand PMR behavior, allocator propagation, and construction semantics.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/propagate_const`
- **Purpose:** Implements `propagate_const<T>` (fundamentals_v2) plus comparisons, swap, hash/comparators.
- **Important symbols/configuration:** SFINAE-heavy constructors/assignments; `get_underlying`; strict static_assert bans (arrays, refs, function ptrs, `void*`).
- **Dependencies:** `<type_traits>`, `<utility>`, `<functional>`.
- **Integration role:** Enforces const-propagation for pointer-like wrappers in TS APIs.
- **Risks:** Requires wrapped type to provide pointer-like `get()` or be raw pointer; many overloads increase ambiguity/diagnostic complexity.
- **Study notes:** Good example of TS-era constrained wrapper design without Concepts.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/regex`
- **Purpose:** PMR regex result aliases.
- **Important symbols/configuration:** `pmr::match_results`, `cmatch/wcmatch/smatch/wsmatch`.
- **Dependencies:** `<regex>`, `<experimental/string>`, `<experimental/memory_resource>`.
- **Integration role:** Makes regex match buffers allocator-polymorphic.
- **Risks:** Behavior still driven by base regex engine performance/quirks.
- **Study notes:** Alias-only, but ties regex storage to PMR strings/allocators.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/set`
- **Purpose:** PMR aliases for ordered sets.
- **Important symbols/configuration:** `pmr::set<Value,Compare>`, `pmr::multiset<Value,Compare>`.
- **Dependencies:** `<set>`, `<experimental/memory_resource>`.
- **Integration role:** PMR container exposure.
- **Risks:** No local logic.
- **Study notes:** Comment banner typo says `list`; implementation itself is straightforward.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/simd`
- **Purpose:** Partial implementation of C++ experimental SIMD (`parallelism_v2`).
- **Important symbols/configuration:** ABI tags (`scalar`, `fixed_size`, `native`), storage backends (`_Scalar/_Array/_VecExt`), proxy ref type, traits (`is_simd*`), many API declarations for casts/reductions/where/math.
- **Dependencies:** `<algorithm>`, `<array>`, `<functional>`, compiler vector extensions (`__attribute__((vector_size))`) when enabled.
- **Integration role:** Provides TS SIMD type system and some constructors/storage mechanics.
- **Risks:** Large surface is declared but not implemented (many TODOs), so usage can fail at link-time; `native` fallback alias appears malformed (`fixed_size<_Tp, ...>` even though alias takes one template arg); vector-extension specialization complexity is compiler-sensitive.
- **Study notes:** Treat as WIP/experimental scaffold, not a complete production SIMD library.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/string`
- **Purpose:** PMR string aliases.
- **Important symbols/configuration:** `pmr::basic_string<charT,traits>`, plus `string/u16string/u32string/wstring`.
- **Dependencies:** `<string>`, `<experimental/memory_resource>`.
- **Integration role:** Base text container aliases used by other PMR wrappers (e.g., regex typedefs).
- **Risks:** No local logic.
- **Study notes:** Central PMR alias header for string types.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/type_traits`
- **Purpose:** Detection idiom utilities in experimental namespace.
- **Important symbols/configuration:** `void_t`, `nonesuch`, `_DETECTOR`, `is_detected`, `detected_t`, `detected_or`, exact/convertible helpers and `_v` constants.
- **Dependencies:** C++14+ (`_LIBCPP_STD_VER > 11`), `<type_traits>`.
- **Integration role:** Generic metaprogramming support for TS APIs.
- **Risks:** Commented-out invocation traits indicate incomplete/deferred part of synopsis.
- **Study notes:** Core utilities mirror widely used Library Fundamentals detection pattern.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/unordered_map`
- **Purpose:** PMR aliases for unordered maps.
- **Important symbols/configuration:** `pmr::unordered_map`, `pmr::unordered_multimap`.
- **Dependencies:** `<unordered_map>`, `<experimental/memory_resource>`.
- **Integration role:** Hash map PMR exposure.
- **Risks:** No local logic.
- **Study notes:** Alias-only.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/unordered_set`
- **Purpose:** PMR aliases for unordered sets.
- **Important symbols/configuration:** `pmr::unordered_set`, `pmr::unordered_multiset`.
- **Dependencies:** `<unordered_set>`, `<experimental/memory_resource>`.
- **Integration role:** Hash set PMR exposure.
- **Risks:** No local logic.
- **Study notes:** Alias-only.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/utility`
- **Purpose:** Defines TS placeholder `erased_type`.
- **Important symbols/configuration:** `struct erased_type`.
- **Dependencies:** `<utility>`, experimental config.
- **Integration role:** Used by allocator-trait logic in `experimental/__memory`.
- **Risks:** Very small surface; compatibility marker only.
- **Study notes:** Read together with `__memory` to understand why `erased_type` exists.

### FILE: `sources/gaming/wine/include/msvcrt/experimental/vector`
- **Purpose:** PMR alias for `std::vector`.
- **Important symbols/configuration:** `pmr::vector<T>`.
- **Dependencies:** `<vector>`, `<experimental/memory_resource>`.
- **Integration role:** Common PMR sequence container alias.
- **Risks:** No local logic.
- **Study notes:** Alias-only, directly backed by `polymorphic_allocator<T>`.

