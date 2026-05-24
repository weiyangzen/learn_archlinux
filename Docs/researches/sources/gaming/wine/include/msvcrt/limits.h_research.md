# Research: sources/gaming/wine/include/msvcrt/limits.h

Source group: `group-019984-7681b0317792`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/limits`

- **Purpose**
  - Provides libc++’s `<limits>` implementation for `std::numeric_limits`, including base templates, arithmetic specializations, and cv-qualified forwarding specializations.
  - Defines `float_round_style` and `float_denorm_style`.

- **Important symbols/configuration**
  - Internal bases: `__libcpp_numeric_limits<_Tp, is_arithmetic<_Tp>::value>`.
  - Integer min/max synthesis: `__libcpp_compute_min`, plus bitwise `__max` construction.
  - Float specializations for `float`, `double`, `long double` using compiler macros (`__FLT_*`, `__DBL_*`, `__LDBL_*`) and builtins (`__builtin_nan*`, `__builtin_huge_val*`).
  - Public API wrapper: `numeric_limits<_Tp>` strips cv via `remove_cv`.
  - Cv wrappers: `numeric_limits<const T>`, `volatile T`, `const volatile T`.
  - Platform conditionals:
    - `traps` true on `__i386__`, `__x86_64__`, `__pnacl__`, `__wasm__`.
    - `long double` `is_iec559` false on `__ppc__/__ppc64__`.

- **Dependencies**
  - `__config`, `type_traits`, `version`, libc++ macro stack (`_LIBCPP_*`), compiler predefined numeric macros/builtins.

- **Integration role**
  - Core type-traits/math limits provider used across C++ standard headers/containers/algorithms in this Wine-packaged libc++ layer (e.g., container `max_size` constraints via `numeric_limits<difference_type>::max()`).

- **Risks**
  - Correctness depends on target compiler predefined macros and ABI macros.
  - Architecture-conditional values (`traps`, `is_iec559`) may diverge from runtime reality on unusual toolchains.
  - Heavily macro-driven; subtle config mismatch can alter constexpr values silently.

- **Study notes**
  - Verify consistency with sibling libc++ headers in this tree (`__config`, `type_traits`) and target ABI defines.
  - Cross-check consumers that rely on `is_modulo`, `max_digits10`, and `is_iec559`.

---

### FILE: `sources/gaming/wine/include/msvcrt/limits.h`

- **Purpose**
  - C CRT-style integer limit macros for Wine’s MSVCRT compatibility layer (`CHAR_BIT`, `INT_MAX`, `SIZE_MAX`, etc.).

- **Important symbols/configuration**
  - Fixed-width-like classic limits: `SCHAR_MIN/MAX`, `INT_MIN/MAX`, `LONG_MIN/MAX`, `LLONG_*`, `_I64_*`, aliases `I64_*`.
  - `CHAR_MIN/MAX` conditional on `__CHAR_UNSIGNED__`.
  - `SIZE_MAX` conditional on `_WIN64` (`UI64_MAX` vs `UINT_MAX`).
  - `MB_LEN_MAX` set to `5`.

- **Dependencies**
  - Includes `<corecrt.h>` for CRT baseline definitions/compatibility context.

- **Integration role**
  - Supplies C macro limits expected by MSVC-targeted code compiled under Wine headers, especially legacy C/C++ codepaths using macros instead of `std::numeric_limits`.

- **Risks**
  - Assumes data-model choices (`long` fixed to 32-bit semantics here), which can conflict with non-Windows-native host assumptions if misused outside intended ABI context.
  - `SIZE_MAX` guarded with `#ifndef SIZE_MAX`; predefinition differences may mask mismatches.

- **Study notes**
  - Check how `corecrt.h` and other Wine CRT headers coordinate these constants.
  - Validate any cross-platform code in repo does not mix host libc limits with these Windows-targeted values.

---

### FILE: `sources/gaming/wine/include/msvcrt/list`

- **Purpose**
  - Full libc++ implementation of `std::list` (doubly-linked list), including iterators, allocator-aware storage, modifiers, splice/merge/sort/reverse, relational ops, and C++20 `erase/erase_if`.

- **Important symbols/configuration**
  - Node model:
    - `__list_node_base` with sentinel-style `__prev_`/`__next_`.
    - `__list_node` storing `__value_`.
    - Pointer adaptation via `__list_node_pointer_traits` and ABI switch `_LIBCPP_ABI_LIST_REMOVE_NODE_POINTER_UB`.
  - Storage engine: `__list_imp` with `__end_` sentinel + `__compressed_pair<size_type, __node_allocator>`.
  - Iterator types: `__list_iterator`, `__list_const_iterator`; debug tracking under `_LIBCPP_DEBUG_LEVEL >= 2`.
  - Core linking helpers: `__unlink_nodes`, `__link_nodes`, `__link_nodes_at_front/back`.
  - Exception safety pattern: `__hold_pointer` (`unique_ptr` + allocator-aware deleter) during node construction.
  - Feature/config gates: `_LIBCPP_CXX03_LANG`, `_LIBCPP_STD_VER`, `_LIBCPP_HAS_NO_DEDUCTION_GUIDES`, `_LIBCPP_NO_EXCEPTIONS`.

- **Dependencies**
  - `memory`, `limits`, `initializer_list`, `iterator`, `algorithm`, `type_traits`, `version`, `__debug`, plus libc++ internal allocator/pointer utilities/macros.

- **Integration role**
  - Canonical sequence container implementation for this libc++ copy; used by higher-level C++ code needing stable iterators and O(1) splice/link operations.
  - Relies on `<limits>` for `max_size()` bound (`min(node_alloc_max_size, numeric_limits<difference_type>::max())`).

- **Risks**
  - Complexity/fragility in pointer-rebinding and debug iterator database maintenance; ABI macro differences can change pointer casting behavior.
  - Many operations rely on exact sentinel/link invariants; subtle corruption bugs are high impact.
  - Some debug-mode iterator housekeeping uses `memmove` over tracking arrays; correctness tied to internal debug DB contracts.
  - Performance caveat: `splice(range)` size update uses `distance` when moving between different lists.

- **Study notes**
  - Focus first on invariant-critical paths: `splice`, `erase`, `merge`, `__sort`, and `swap`.
  - If auditing behavior, compare release vs `_LIBCPP_DEBUG_LEVEL >= 2` paths for iterator invalidation consistency.
  - For allocator semantics, trace `propagate_on_container_*` branches in copy/move/swap paths.

