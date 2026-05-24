# Research: sources/gaming/wine/include/msvcrt/type_traits

Source group: `group-019992-b8c00c6dee28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/msvcrt/tuple`

**Purpose**
- libc++ `std::tuple` implementation used in Wine’s MSVCRT-facing C++ headers.
- Provides storage, construction/assignment rules, tuple utilities (`get`, `tie`, `make_tuple`, `forward_as_tuple`, `tuple_cat`), relational operators, and C++17 `apply`/`make_from_tuple`.

**Important symbols / configuration**
- Core internals: `__tuple_leaf`, `__tuple_impl`, `tuple<_Tp...>`, `tuple<>`.
- Empty-base optimization path: `__tuple_leaf<_Ip, _Hp, true>` when `is_empty<_Hp>` and not final.
- Constructor gating logic: `_CheckArgsConstructor`, `_CheckTupleLikeConstructor`, `_PackExpandsToThisTuple`, `__tuple_constructible`, `__tuple_convertible`, `__tuple_assignable`.
- Feature/config macros: `_LIBCPP_CXX03_LANG`, `_LIBCPP_STD_VER`, `_LIBCPP_ENABLE_TUPLE_IMPLICIT_REDUCED_ARITY_EXTENSION`, `_LIBCPP_HAS_NO_DEDUCTION_GUIDES`.
- Type-based `get<T>` uniqueness checks via `__find_exactly_one_t` (`not found` and `ambiguous` static_assert paths).

**Dependencies**
- Internal libc++ headers: `__config`, `__tuple`, `__functional_base`.
- Standard headers: `cstddef`, `type_traits`, `utility`, `version`.
- Heavy reliance on type traits and invoke machinery from `type_traits`.

**Integration role**
- Foundational metaprogramming/runtime building block used by many templates (pair piecewise construction, forwarding/composition APIs, tuple-like adaptation).
- Exposes ABI-sensitive behavior for tuple comparison/order/swap and allocator-aware construction.

**Risks / edge cases**
- Very dense SFINAE and overload-selection matrix; easy to regress constructor ambiguity or implicit/explicit conversion behavior.
- Reduced-arity implicit extension macro can alter constructor selection and compatibility.
- Reference element handling is strict (`static_assert` on binding temporaries/default-constructing refs), which can break questionable legacy code.
- `tuple_cat`/forwarding pathways can be subtle around cv/ref propagation and value category preservation.

**Study notes**
- Read in this order: `__tuple_leaf` storage model -> `__tuple_impl` expansion mechanics -> public constructor enablement traits -> `get`/`tuple_cat`/`apply`.
- When debugging call-site issues, check which constructor branch was enabled by `_CheckArgsConstructor` first.

---

## `sources/gaming/wine/include/msvcrt/type_traits`

**Purpose**
- Large libc++ `std::type_traits` implementation (plus related utility primitives like `move`, `forward`, `declval`, `swap`, invoke traits).
- Supplies compile-time type classification, transformation, relationship, constructibility/invocability/noexcept traits, and C++14/17 variable-template aliases.

**Important symbols / configuration**
- Core primitives: `integral_constant`, `true_type`, `false_type`, `enable_if`, `conditional`, `__void_t`, `__identity`.
- Logical/meta helpers: `__lazy_and`, `__lazy_or`, `__lazy_not`, `__and_`, `__or_`, `__not_`, later `conjunction`/`disjunction`/`negation`.
- Invocation subsystem: `__invoke`, `__invoke_constexpr`, `__invokable_r`, `invoke_result`, `is_invocable`, `is_nothrow_invocable`.
- Construction/assignment/destruction traits include compiler-builtin and fallback paths (`__has_feature`, `__GNUC_VER`, `_LIBCPP_HAS_NO_*`).
- ABI/feature toggles throughout: `_LIBCPP_STD_VER`, `_LIBCPP_CXX03_LANG`, `_LIBCPP_HAS_NO_VARIADICS`, `_LIBCPP_HAS_NO_RVALUE_REFERENCES`, `_LIBCPP_HAS_NO_VARIABLE_TEMPLATES`, `_LIBCPP_UNDERLYING_TYPE`, endianness macro block.

**Dependencies**
- Includes: `__config`, `cstddef`, `version`.
- Forward declarations: `pair`, `reference_wrapper`, `hash`.
- Internally underpins and is consumed by other headers (`tuple`, `functional`, containers, algorithms).

**Integration role**
- Central compile-time infrastructure for nearly all modern C++ headers in this tree.
- Provides compatibility layers for different compilers/language levels, enabling Wine’s MSVCRT C++ headers to behave like libc++ across toolchains.

**Risks / edge cases**
- Complexity and conditional compilation breadth create high regression risk across compilers/standards.
- Behavior can differ materially between builtin-backed and fallback trait implementations (especially `is_constructible`, `is_convertible`, invocability/noexcept traits).
- ABI/ODR sensitivity: traits and inline variable templates must remain consistent across translation units and language modes.
- Legacy C++03 compatibility branches are large and easy to overlook during changes.

**Study notes**
- Treat this as layered: primitives -> basic traits -> advanced traits -> invoke/result_of -> swappability -> C++17/20 additions.
- For debugging trait surprises, first identify active macro path (builtin vs fallback, C++03 vs modern, variadic vs non-variadic).

---

## `sources/gaming/wine/include/msvcrt/typeindex`

**Purpose**
- libc++ `std::type_index` wrapper around `std::type_info` for ordered/hashable RTTI keys.

**Important symbols / configuration**
- Class `type_index` stores `const type_info* __t_`.
- Operators delegate to `type_info` (`==`, `!=`, `before`-based ordering).
- Hash support specialization: `hash<type_index>` returning `hash_code()`.
- Uses `_NOEXCEPT`, `_LIBCPP_TEMPLATE_VIS`, `_LIBCPP_INLINE_VISIBILITY`.

**Dependencies**
- Includes: `__config`, `typeinfo`, `__functional_base`.
- Depends on `type_info` semantics from `typeinfo` header and runtime RTTI implementation.

**Integration role**
- Enables use of runtime type identity as keys in associative/unordered containers in MSVCRT-compatible C++ code.

**Risks / edge cases**
- Ordering is implementation-defined via `type_info::before`; not a semantic ordering beyond stable strict-weak ordering.
- Cross-module/runtime RTTI consistency assumptions can be fragile in mixed ABI environments.

**Study notes**
- Very thin header; real semantics come from `type_info` behavior and ABI mode in `typeinfo`.

---

## `sources/gaming/wine/include/msvcrt/typeinfo`

**Purpose**
- libc++ `std::type_info`, `bad_cast`, `bad_typeid` declarations/inline logic, with ABI-specific RTTI behavior and exception helper `__throw_bad_cast`.

**Important symbols / configuration**
- ABI split:
- Microsoft path: includes `<vcruntime_typeinfo.h>` when `_LIBCPP_ABI_MICROSOFT && !_LIBCPP_NO_VCRUNTIME`.
- Non-MS path defines `std::type_info` internals directly.
- Non-unique RTTI handling (`_LIBCPP_HAS_NONUNIQUE_TYPEINFO`): stores RTTI pointer with bit flag, compares by address fast-path then by name (`strcmp`) fallback.
- Functions: `name()`, `before()`, `hash_code()`, `operator==/!=` have distinct implementations by ABI/macro path.
- Exception classes: `bad_cast`, `bad_typeid`.
- Internal throw helper: `__throw_bad_cast()` throws unless `_LIBCPP_NO_EXCEPTIONS`, then aborts.

**Dependencies**
- Includes: `__config`, `exception`, `cstddef`, `cstdint`, and optionally `cstdlib`/`vcruntime_typeinfo.h`.
- Relied on by `typeindex` and any RTTI consumers.

**Integration role**
- Core RTTI contract layer bridging compiler/runtime ABI differences in Wine’s C++ runtime compatibility surface.
- Critical for dynamic casts, `typeid`, and any type-erasure/type registry keyed by RTTI.

**Risks / edge cases**
- ABI-conditional behavior is sensitive; incorrect macro environment can cause mismatched RTTI semantics.
- Non-unique RTTI mode introduces string-compare/hash fallback costs and correctness dependence on RTTI name stability.
- Exception-disabled mode changes failure behavior from throw to process abort.

**Study notes**
- First determine active ABI branch before analyzing behavior.
- For cross-module RTTI issues, inspect whether non-unique RTTI path is active and how names are produced/compared.

---

## `sources/gaming/wine/include/msvcrt/uchar.h`

**Purpose**
- MinGW-w64 C11 Unicode conversion header for UTF-16/UTF-32 multibyte conversion APIs.

**Important symbols / configuration**
- Conditionally defines `char16_t` and `char32_t` for older/non-C++0x compiler modes.
- Defines `__STDC_UTF_16__` and `__STDC_UTF_32__` as `1` if absent.
- Declares:
- `mbrtoc16`, `c16rtomb`
- `mbrtoc32`, `c32rtomb`
- Uses `extern "C"` in C++ mode.

**Dependencies**
- `stddef.h` (`size_t`), `stdint.h` (`uint_least16_t/32_t`), `wchar.h` (`mbstate_t`).

**Integration role**
- Supplies C11 Unicode conversion entry points and type compatibility in the MSVCRT include surface, especially for mixed C/C++ portability.

**Risks / edge cases**
- Conditional `char16_t`/`char32_t` typedef logic is compiler/version sensitive; potential conflicts if toolchain already defines these differently.
- Actual conversion semantics and locale/state behavior depend on runtime implementation, not this header.

**Study notes**
- This file is declaration-focused; implementation behavior should be traced in CRT source providing these functions.

---

## `sources/gaming/wine/include/msvcrt/unistd.h`

**Purpose**
- Minimal compatibility shim mapping POSIX-like include expectation to MSVCRT headers.

**Important symbols / configuration**
- No declarations of its own; just includes `<io.h>` and `<process.h>`.

**Dependencies**
- Entirely dependent on those two headers for symbols.

**Integration role**
- Lets code including `unistd.h` in this environment pick up common low-level I/O/process APIs from MSVC-compatible headers.

**Risks / edge cases**
- Very incomplete compared to POSIX `unistd.h`; portability assumptions from Unix code may fail.
- Symbol availability/behavior follows MSVCRT, not POSIX semantics.

**Study notes**
- Treat as alias/header bridge, not a standards-complete unistd implementation.

