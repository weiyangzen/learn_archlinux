# Research: sources/gaming/wine/include/msvcrt/malloc.h

Source group: `group-019985-49a1af05229d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/locale`
- **Purpose:** Large libc++ `<locale>` implementation header embedded under Wine’s `msvcrt` include tree; defines locale facets and parsing/formatting engines for numbers, time, money, messages, and charset conversion.
- **Important symbols/config:**
  - `_LIBCPP_GET_C_LOCALE` selects C-locale source per platform (`0`, `LC_C_LOCALE`, or `__cloc()`).
  - Core parsing helpers: `__scan_keyword`, `__num_get`, `__num_put`, `__check_grouping`.
  - Facets: `num_get/num_put`, `time_get/time_put`, `money_get/money_put`, `messages`, plus `*_byname`.
  - Converters/buffers: `wstring_convert`, `wbuffer_convert`.
  - Feature/config toggles: `_LIBCPP_ABI_OPTIMIZED_LOCALE_NUM_GET`, `_LIBCPP_HAS_CATOPEN`, `_LIBCPP_CXX03_LANG`.
- **Dependencies:** libc++ internals (`<__config>`, `<__locale>`, `<__tree>`-adjacent infra), C runtime locale APIs (`_strtod_l`, `_strtoll_l`, `_snprintf_l`, `catopen/catgets` when enabled), stream/iterator/memory facilities.
- **Integration role:** Supplies the C++ standard locale subsystem behavior expected by binaries using Wine’s MSVCRT-compatible headers; bridges std facets to C-locale primitives.
- **Risks/edge cases:**
  - Heavy macro-conditional behavior can diverge across targets/ABIs.
  - Numeric parsing accepts locale grouping/separators; malformed grouping sets `failbit` late.
  - Unsigned parsing handles leading `-` then negates result, which is standards-aligned but surprising.
  - `wstring_convert`/`wbuffer_convert` perform dynamic growth loops; failure modes rely on `range_error`/`bad_alloc`.
  - Messages catalog path is effectively stubbed when `_LIBCPP_HAS_CATOPEN` is absent.
- **Study notes:** Best read in pipelines:
  1. `num_get`: stage1(base) → stage2(tokenize/group) → stage3(convert with `_strto*_l`).
  2. `num_put`: stage1(format narrow) → stage2(widen/group) → stage3(padding/output).
  3. `time_get`: primitive scanners + `%`-format dispatcher.
  4. `money_get/money_put`: pattern-driven finite-state parse/format with locale signs/symbol/grouping.

### FILE: `sources/gaming/wine/include/msvcrt/locale.h`
- **Purpose:** MSVCRT-compatible C locale declarations and constants for Wine.
- **Important symbols/config:**
  - Category constants `LC_ALL..LC_TIME`, plus `LC_MIN/LC_MAX`.
  - `struct lconv` including extra wide-string fields when `_MSVCR_VER >= 100`.
  - Thread-locale control flags (`_ENABLE_PER_THREAD_LOCALE*`, `_DISABLE_*`).
  - APIs: `setlocale`, `_wsetlocale`, `localeconv`, `_configthreadlocale`, `_create_locale/_wcreate_locale`, `_get_current_locale`, `_free_locale`.
- **Dependencies:** `corecrt.h` for `_ACRTIMP`, calling convention, `_locale_t`, and CRT version macros.
- **Integration role:** Defines locale ABI surface used by C/C++ code targeting Microsoft CRT semantics under Wine.
- **Risks/edge cases:**
  - ABI compatibility depends on exact struct layout and macro values.
  - `_MSVCR_VER`-gated `lconv` fields can change binary layout expectations across builds.
  - Per-thread/global locale flag misuse can produce non-obvious behavior in multithreaded code.
- **Study notes:** Treat as ABI contract header; implementation behavior is elsewhere, but constants/layout here are critical for compatibility.

### FILE: `sources/gaming/wine/include/msvcrt/malloc.h`
- **Purpose:** Declares CRT heap-management and heap-diagnostics interfaces compatible with MSVCRT.
- **Important symbols/config:**
  - Heap status codes: `_HEAPEMPTY`, `_HEAPOK`, `_HEAPBADBEGIN`, etc.
  - `_HEAPINFO` structure (`_pentry`, `_size`, `_useflag`) for `_heapwalk`.
  - `_amblksiz` access differs on `__i386__` (`__p__amblksiz()` indirection) vs extern variable.
  - APIs: `_heapchk`, `_heapwalk`, `_heapset`, `_heapused`, `_heapmin`, `_heapadd`, `_get_heap_handle`, `_get/_set_sbh_threshold`.
  - `alloca` mapping via compiler builtins/macros.
- **Dependencies:** `corecrt.h`, `corecrt_malloc.h`.
- **Integration role:** Exposes legacy/debug heap control used by older Windows-targeted code and diagnostics tooling.
- **Risks/edge cases:**
  - These APIs are CRT-implementation-specific and easy to misuse outside expected allocator context.
  - `alloca` macro behavior varies by compiler/arch and can create stack-overflow risk.
  - `_HEAPINFO` uses pointer/int conventions that are ABI-sensitive.
- **Study notes:** Separate “normal allocation” (`malloc/free`) from these introspection APIs; they are mostly compatibility/debug hooks.

### FILE: `sources/gaming/wine/include/msvcrt/map`
- **Purpose:** libc++ implementation of `std::map` and `std::multimap` templates (ordered associative containers) adapted into this include tree.
- **Important symbols/config:**
  - Backing storage is `__tree<...>` with comparator wrapper `__map_value_compare`.
  - Key/value wrapper `__value_type` handles `pair<const Key, T>` internals.
  - Iterator adapters: `__map_iterator`, `__map_const_iterator`.
  - C++17+ features under `_LIBCPP_STD_VER > 14`: node handles (`extract`, `insert(node_type)`), `merge`, `try_emplace`, `insert_or_assign`.
  - Transparent lookup overloads gated by comparator transparency traits.
- **Dependencies:** libc++ internals (`<__tree>`, `<__node_handle>`, allocator traits, type traits, utility headers).
- **Integration role:** Provides standard map/multimap semantics for C++ consumers in this toolchain/compatibility layer.
- **Risks/edge cases:**
  - Behavior and available APIs vary significantly with `_LIBCPP_STD_VER` and `_LIBCPP_CXX03_LANG`.
  - Allocator compatibility assertions in node-handle/merge paths can hard-fail in debug builds.
  - `at()` throws `out_of_range` when exceptions are enabled; behavior differs with `_LIBCPP_NO_EXCEPTIONS`.
  - Subtle complexity differences between unique vs multi-key operations (`__insert_unique` vs `__insert_multi`).
- **Study notes:** Track operations through `__tree_` calls; most map logic is forwarding plus API/ABI shaping around `__tree`.

### FILE: `sources/gaming/wine/include/msvcrt/math.h`
- **Purpose:** MSVCRT-style math header exposing C99/C11-ish and Microsoft-specific math APIs, macros, and classification helpers.
- **Important symbols/config:**
  - Error/exception structs: `_exception`, `_complex`; error codes `_DOMAIN.._PLOSS`.
  - Large function surface: trig/hyperbolic, exp/log, gamma, rounding, classification, long-double variants.
  - Compatibility aliases/macros: `copysign` mapping, `INFINITY/NAN/HUGE_VAL`, `FP_*`, `is*` macros/templates.
  - Architecture/version gating controls inline wrappers vs imported symbols (`__i386__`, `__x86_64__`, `_MSVCR_VER`, `_UCRT`, `_NO_CRT_MATH_INLINE`).
- **Dependencies:** `corecrt.h`, optionally `corecrt_math_defines.h`; compiler builtins when available.
- **Integration role:** Normalizes math API surface for Wine’s MSVCRT compatibility across compilers and CRT generations.
- **Risks/edge cases:**
  - Mixed inline-vs-imported implementations may produce subtle ABI/precision differences across targets.
  - Strict-aliasing-sensitive bit-casts appear in fallback classification helpers.
  - Long double support is conditional and often routed through `double` behavior when `long double` is 8 bytes.
  - Macro-based `is*` behavior differs by `_UCRT` and compiler builtin availability.
- **Study notes:** When debugging behavior, first identify active configuration path (`_UCRT`, arch, `_MSVCR_VER`), then verify whether a symbol is inline wrapper, macro, or true CRT call.

