# Research: sources/gaming/wine/include/msvcrt/unordered_set

Source group: `group-019993-0b8453a42a89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/msvcrt/unordered_map`

**Purpose**
- Provides `std::unordered_map` and `std::unordered_multimap` in this msvcrt/libc++ header set, including modern C++ feature gates (C++14/17/20 APIs).
- Implements both containers as thin policy wrappers over internal `__hash_table`.

**Important symbols/configuration**
- Internal adapters for key extraction and EBO:
  - `__unordered_map_hasher<_Key,_Cp,_Hash,...>`
  - `__unordered_map_equal<_Key,_Cp,_Pred,...>`
- Node/value internals:
  - `__hash_value_type` stores `pair<const key_type, mapped_type>` with mutable assignment helpers.
  - `__hash_map_node_destructor` handles partial construction teardown.
- Iterator wrappers:
  - `__hash_map_iterator`, `__hash_map_const_iterator`.
- Feature gates:
  - `_LIBCPP_STD_VER > 14`: node handles, `try_emplace`, `insert_or_assign`, `merge`, `extract`.
  - `_LIBCPP_CXX03_LANG`: alternate constructors/assignment paths.
  - `_LIBCPP_DEBUG_LEVEL >= 2`: iterator ownership assertions via debug DB.

**Dependencies**
- Internal libc++ headers: `__config`, `__hash_table`, `__node_handle`, `__debug`.
- Standard headers: `functional`, `stdexcept`, `tuple`, `version`.

**Integration role**
- Core associative-hash container implementation used by higher-level C++ code in this compatibility tree.
- Centralizes allocator/hasher/predicate semantics through shared `__hash_table` machinery.

**Risks**
- `at()` throws only when exceptions are enabled; under `_LIBCPP_NO_EXCEPTIONS`, missing key path has no throw guard.
- Heavy macro/version branching increases maintenance and ABI-compatibility risk.
- `merge`/node-handle operations depend on allocator compatibility checks (assert-driven behavior).

**Study notes**
- Read this file together with `__hash_table` first; most behavior delegates there.
- Focus on differences between unique (`__insert_unique`) and multi (`__insert_multi`) paths.
- Track debug-only assertions vs release behavior when auditing iterator misuse.

---

## `sources/gaming/wine/include/msvcrt/unordered_set`

**Purpose**
- Provides `std::unordered_set` and `std::unordered_multiset` for the same libc++ compatibility layer.
- Uses `__hash_table` directly with set semantics (value == key).

**Important symbols/configuration**
- Main templates:
  - `unordered_set<_Value,_Hash,_Pred,_Alloc>`
  - `unordered_multiset<_Value,_Hash,_Pred,_Alloc>`
- Iterator model is const-based (`iterator` aliases const iterator types), matching set key immutability.
- Feature gates:
  - `_LIBCPP_STD_VER > 14`: node handles, `extract`, `merge`.
  - `_LIBCPP_CXX03_LANG`: legacy constructor/assignment paths.
  - `_LIBCPP_DEBUG_LEVEL >= 2`: iterator/container ownership checks.

**Dependencies**
- Internal: `__config`, `__hash_table`, `__node_handle`, `__debug`.
- Standard: `functional`, `version`.

**Integration role**
- Companion to `unordered_map`; provides hash-set primitives with same allocator/debug/version behavior.
- Shared implementation style ensures consistent behavior across unordered containers.

**Risks**
- Same macro-heavy multi-standard paths as map header; subtle divergence risk between C++03/C++11+/C++17 codepaths.
- Move-with-different-allocator path re-inserts element-by-element, which can affect performance and exception surface.
- Debug assertions enforce iterator provenance only at higher debug levels.

**Study notes**
- Compare with `unordered_map` to isolate only semantic differences (unique/multi + value/key handling).
- Inspect `__table_.__count_unique` vs `__count_multi`, and `equal_range` behavior for duplicates.

---

## `sources/gaming/wine/include/msvcrt/utility`

**Purpose**
- Implements major `<utility>` facilities plus hash infrastructure used across containers/algorithms.
- Includes `rel_ops`, `swap`, `pair`, tuple interop, integer sequences, `exchange`, in-place tags, and many `std::hash` specializations.

**Important symbols/configuration**
- Generic helpers: `swap_ranges`, array `swap`, `move_if_noexcept`, `as_const`.
- `pair`:
  - Rich SFINAE constructor/assignment matrix.
  - `piecewise_construct` support.
  - `get<I>` and type-based `get<T>` overloads.
- Metaprogramming: `integer_sequence`, `index_sequence`, `make_index_sequence`.
- Hash internals:
  - `__murmur2_or_cityhash` (32-bit Murmur2 / 64-bit CityHash-style path).
  - `__scalar_hash`, `__hash_combine`, pointer/integral/floating/nullptr/enum hashing.
  - `__has_enabled_hash` / `__enable_hash_helper` constraints.

**Dependencies**
- Internal: `__config`, `__tuple`, `__debug`.
- Standard C headers: `cstddef`, `cstring`, `cstdint`, plus `type_traits`, `initializer_list`, `version`.

**Integration role**
- Foundational header for both language utilities (`pair`, forwarding helpers) and container hashing behavior.
- Hash machinery here underpins unordered containers elsewhere in this tree.

**Risks**
- Hash functions are non-cryptographic; collision resistance is not suitable for adversarial input scenarios.
- Low-level hashing uses unions/memory views and platform-specific handling (e.g., long double padding branches), which can be portability-sensitive.
- ABI/config macros (`_LIBCPP_*`) strongly influence behavior and binary compatibility.

**Study notes**
- For container behavior, prioritize `pair` semantics and `hash` specializations.
- For portability review, focus on architecture-dependent hash branches and `_LIBCPP_STD_VER` gates.

---

## `sources/gaming/wine/include/msvcrt/vadefs.h`

**Purpose**
- Defines `va_list` and `_crt_va_*` macros for variable-argument handling in an msvcrt-compatible way.
- Selects implementation by compiler/architecture, including Microsoft ABI handling on GCC x86_64.

**Important symbols/configuration**
- `_ADDRESSOF(v)`:
  - C++ uses `reinterpret_cast<const char&>` trick to avoid overloaded `operator&`.
- Compiler/arch branches:
  - `__GNUC__ && __x86_64__`: `typedef __builtin_ms_va_list va_list;` and `__builtin_ms_va_*`.
  - `__GNUC__ || __clang__`: generic `__builtin_va_list` path.
  - Fallback: `typedef char* va_list;` with i386-only stack macros (`_INTSIZEOF`, `_crt_va_arg`, etc.).

**Dependencies**
- Includes `corecrt.h` only.

**Integration role**
- Low-level CRT compatibility header used by varargs-dependent msvcrt headers/functions.
- Ensures ABI-correct vararg handling where compiler builtins support it.

**Risks**
- Fallback branch is only concretely implemented for `__i386__`; other non-builtin paths may be incomplete.
- ABI correctness is sensitive to selecting the right builtin family (`ms` vs generic) on x86_64.

**Study notes**
- When debugging varargs issues, verify which preprocessor branch is active first.
- On x86_64/GCC, confirm use of `__builtin_ms_va_list` to match MS calling convention expectations.

