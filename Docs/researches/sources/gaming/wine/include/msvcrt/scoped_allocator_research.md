# Research: sources/gaming/wine/include/msvcrt/scoped_allocator

Source group: `group-019989-db50e164c0a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/msvcrt/regex`

- **Purpose**
  - Provides a full libc++-style `<regex>` implementation (not just declarations): parsing, execution, match/result containers, iterators, and replace helpers for `std::basic_regex` and friends in Wine’s MSVCRT include set.

- **Important symbols/configuration**
  - `regex_constants::{syntax_option_type, match_flag_type, error_type}` with bitwise operators and internal flags (`__no_update_pos`, `__full_match`).
  - `regex_traits<_CharT>` locale-aware character/collation/class handling, including platform-specific `__regex_word`.
  - Internal VM/NFA-like engine:
    - State carrier `__state`, polymorphic nodes `__node` and many concrete node types (`__loop`, `__alternate`, `__back_ref*`, `__word_boundary`, anchors, char matchers, bracket matcher, lookahead).
  - Parser stack in `basic_regex` via large `__parse_*` family for grammars: ECMAScript, basic, extended, awk, grep, egrep.
  - Matching/search pipeline: `__match_at_start_*`, `__search`, public `regex_search`, `regex_match`.
  - Result/iteration utilities: `sub_match`, `match_results`, `regex_iterator`, `regex_token_iterator`, `regex_replace`.
  - Guard: `_LIBCPP_REGEX_COMPLEXITY_FACTOR 4096` used to trigger `error_complexity`.

- **Dependencies**
  - libc++ internals (`<__config>`, `<__locale>`, `_LIBCPP_*` macros), STL containers/algorithms/iterators/strings.
  - External helper symbols declared but defined elsewhere: `__get_collation_name`, `__get_classname`, and specialized `__match_any_but_newline` exec for `char`/`wchar_t`.

- **Integration role**
  - Core C++ regex runtime for Wine’s libc++-flavored MSVCRT headers; likely consumed by C++ code expecting standard `<regex>` behavior and ABI-compatible types.

- **Risks**
  - Backtracking/state explosion remains possible; complexity cap throws at runtime.
  - Locale/collation behavior includes FreeBSD-specific assumptions and platform branches, so cross-platform consistency is delicate.
  - Uses internal/non-standard flags and many internal helper classes; fragile for downstream code relying on implementation details.
  - Iterator overloads sometimes materialize temporary strings, affecting performance and subtle position semantics.

- **Study notes**
  - Read flow in this order: `basic_regex::__parse` → `__push_*` node construction → `__match_at_start_*` executor.
  - Compare ECMAScript vs POSIX paths (`__match_at_start_ecma`, `_posix_nosubs`, `_posix_subs`) to understand behavior differences.
  - Bracket/collation handling (`__bracket_expression`, `__parse_*class*`) is a high-complexity hotspot.

---

## `sources/gaming/wine/include/msvcrt/scoped_allocator`

- **Purpose**
  - Implements libc++ `std::scoped_allocator_adaptor` for C++11+ to propagate nested allocators into element/subobject construction.

- **Important symbols/configuration**
  - Trait combiners across allocator packs:
    - `__get_poc_copy_assignment`, `__get_poc_move_assignment`, `__get_poc_swap`, `__get_is_always_equal`.
  - Storage scaffolding:
    - `__scoped_allocator_storage<_OuterAlloc, _InnerAllocs...>` and single-allocator specialization.
  - Allocator unwrapping helper:
    - `__outermost` + `__has_outer_allocator` to find allocator actually used for `allocator_traits::construct/destroy`.
  - `scoped_allocator_adaptor` APIs:
    - `allocate/deallocate/max_size`, `construct` overload family (including `pair` + `piecewise_construct`), `destroy`, `select_on_container_copy_construction`, equality operators.
  - Compile gate: excluded under `_LIBCPP_CXX03_LANG`.

- **Dependencies**
  - `<memory>` allocator traits machinery, type traits/SFINAE, tuple utilities, libc++ config/version macros.

- **Integration role**
  - Enables allocator-aware nested container/value construction semantics expected by modern standard containers in MSVCRT-compatible C++ builds.

- **Risks**
  - Heavy SFINAE/overload routing (`__uses_alloc_ctor` + tuple transforms) is correctness-sensitive and hard to debug when types are allocator-aware.
  - Behavior depends on allocator trait correctness from user allocators; mis-specified traits can silently alter propagation/swap/move semantics.
  - Recursive adaptor layering makes equality/propagation semantics non-trivial.

- **Study notes**
  - Follow `construct` path by tag (`integral_constant<int,0/1/2>`) to understand allocator injection forms.
  - Check `__outermost` use sites to see why construction delegates to outermost allocator rather than immediate layer.

---

## `sources/gaming/wine/include/msvcrt/search.h`

- **Purpose**
  - Declares C runtime search/sort APIs (`_lfind`, `_lsearch`, `bsearch`, `bsearch_s`, `qsort`) and provides inline non-underscored wrappers for `lfind`/`lsearch`.

- **Important symbols/configuration**
  - Export/calling-convention annotations: `_ACRTIMP`, `__cdecl`.
  - C linkage guarded by `extern "C"` for C++.
  - Wrapper inlines:
    - `lfind(...) -> _lfind(...)`
    - `lsearch(...) -> _lsearch(...)`

- **Dependencies**
  - `corecrt.h` for CRT base types/macros (`size_t`, `rsize_t`, import/export annotations).

- **Integration role**
  - Thin compatibility header mapping MSVCRT search/sort entry points for both C and C++ consumers in Wine.

- **Risks**
  - Comparator function signatures must match exactly; mismatches are UB-prone at runtime.
  - `_lsearch` mutates array content/size; callers must ensure capacity and correct `array_size` ownership.
  - Header comment says “Heap definitions,” which is misleading and may confuse maintenance.

- **Study notes**
  - Treat this as ABI surface only; implementation behavior lives elsewhere.
  - Verify secure variant (`bsearch_s`) callback/context usage at call sites when auditing safety.

