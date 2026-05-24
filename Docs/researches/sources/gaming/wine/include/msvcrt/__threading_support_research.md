# Research: sources/gaming/wine/include/msvcrt/__threading_support

Source group: `group-019976-57e075ec0bd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/msvcrt/__hash_table`

**Purpose**
- Internal libc++ backbone for unordered containers (`unordered_map`, `unordered_multimap`, and set variants via value traits).
- Implements node layout, bucket management, iterators, insertion/erase/find, rehashing, allocator-aware ownership, and C++17 node-handle merge/extract hooks.

**Important symbols / configuration**
- Core types: `__hash_node_base`, `__hash_node`, `__hash_table<_Tp,_Hash,_Equal,_Alloc>`.
- Key/value adaptation: `__hash_key_value_types`, `__hash_node_types`, `__make_hash_node_types`.
- Hash/bucket helpers: `__constrain_hash`, `__is_hash_power2`, `__next_hash_pow2`, `__next_prime`.
- Iterator families: `__hash_iterator`, `__hash_const_iterator`, local iterators.
- ABI/feature switches: `_LIBCPP_CXX03_LANG`, `_LIBCPP_STD_VER > 14`, `_LIBCPP_DEBUG_LEVEL`, `_LIBCPP_ABI_FIX_UNORDERED_*`.

**Dependencies**
- Heavy use of `<memory>`, allocator traits/rebinding, `<type_traits>`, `<utility>`, `<cmath>`, debug DB (`<__debug>`), and node-handle infra.

**Integration role**
- Shared internal engine used by public unordered containers; provides behavior guarantees (load factor, iterator semantics, exception safety paths) and allocator propagation logic.

**Risks**
- Complex pointer-rebinding assumptions (`static_assert` guards): custom allocators/pointers can fail hard.
- Debug/non-debug divergence (`_LIBCPP_DEBUG_LEVEL`) affects iterator bookkeeping/invalidation behavior.
- Rehash and bucket-link maintenance are subtle; regressions likely if touched without full unordered-container tests.
- `goto __done` path in `__emplace_unique_key_args` is easy to misread during maintenance.

**Study notes**
- Trace insertion flow in three stages: prepare (`__node_insert_*_prepare`) → perform (`__node_insert_*_perform`) → wrapper (`__node_insert_*` / emplace).
- Understand sentinel design: `__p1_.first()` as before-begin node + per-bucket “previous node” pointers.
- Compare unique vs multi semantics before modifying any equality/hash path.

---

## `sources/gaming/wine/include/msvcrt/__locale`

**Purpose**
- Internal locale framework for libc++: locale object model, facets (`collate`, `ctype`, `codecvt`, `numpunct`), locale guards, and UTF narrowing/widening helpers.

**Important symbols / configuration**
- Wrapper `class locale_t` for MSVCRT-like locale handles (`_locale_t`) plus locale-string tracking.
- `__libcpp_locale_guard` has platform-specific behavior:
  - non-`_LIBCPP_LOCALE__L_EXTENSIONS`: uses `uselocale`.
  - `_LIBCPP_MSVCRT_LIKE`: switches per-thread C locale categories via `setlocale` + `_configthreadlocale`.
- Facet base and IDs: `locale::facet`, `locale::id`, `has_facet`, `use_facet`.
- Character classification masks in `ctype_base` vary by platform macros (`__GLIBC__`, `_LIBCPP_MSVCRT_LIKE`, BSD, etc.).
- Conversion helpers: `__narrow_to_utf8<N>`, `__widen_from_utf8<N>` using codecvt facets.

**Dependencies**
- `<locale.h>`, `<xlocinfo>`, `<mutex>`, C ctype/locale APIs, and many platform macros for ABI compatibility.

**Integration role**
- Supplies locale-sensitive behavior to iostreams, string collation/comparison, classification, and code conversion facets across libc++ internals.

**Risks**
- Platform-conditional branches are extensive; easy to break one OS/runtime while fixing another.
- Locale guard on MSVCRT mutates thread locale category state; incorrect restore logic can leak locale changes.
- `codecvt`-based UTF transforms throw runtime errors on unsupported conversion paths.

**Study notes**
- Read in layers: `locale`/facet lifecycle first, then concrete facets (`ctype`, `codecvt`, `numpunct`), then UTF helper structs.
- Track macro gates carefully; behavior is not uniform across libc targets.

---

## `sources/gaming/wine/include/msvcrt/__mutex_base`

**Purpose**
- Internal implementation layer for standard synchronization primitives: `mutex`, lock tags, `lock_guard`, `unique_lock`, `condition_variable`, and timed wait helpers.

**Important symbols / configuration**
- `mutex` wraps `__libcpp_mutex_t` from `__threading_support`.
- Lock tags: `defer_lock_t`, `try_to_lock_t`, `adopt_lock_t` (constexpr or extern depending on build mode).
- `unique_lock` state machine: pointer + ownership flag, move-only (C++11+), throws system errors on misuse.
- `condition_variable` APIs plus template wait predicates and timeout conversions.
- Macro gates: `_LIBCPP_HAS_NO_THREADS`, `_LIBCPP_CXX03_LANG`, thread-safety annotations.

**Dependencies**
- `<chrono>`, `<system_error>`, and `__threading_support` backend functions/types.

**Integration role**
- Bridges public `<mutex>/<condition_variable>` semantics to platform thread backend abstraction.

**Risks**
- Misuse paths deliberately throw (`EPERM`, `EDEADLK`); callers relying on UB-like behavior will break.
- Timed wait uses `system_clock` and `steady_clock` interplay; clock drift/precision behavior should be validated per platform backend.
- No-thread builds exclude most class definitions; downstream code must respect macro guards.

**Study notes**
- Validate ownership transitions in `unique_lock` before changing constructors/operators.
- For timeout issues, inspect `wait_for` conversion path and `__do_timed_wait`.

---

## `sources/gaming/wine/include/msvcrt/__node_handle`

**Purpose**
- C++17 node-handle machinery for associative containers: movable extracted nodes with allocator tracking, for merge/extract/insert-return APIs.

**Important symbols / configuration**
- `__basic_node_handle<_NodeType,_Alloc,_MapOrSetSpecifics>`.
- Storage: node pointer `__ptr_` + `optional<allocator_type> __alloc_`.
- Destruction path uses `__generic_container_node_destructor` specialization provided by container internals.
- Map/set specializations:
  - `__set_node_handle_specifics::value()`
  - `__map_node_handle_specifics::key()/mapped()`
- Result carrier: `__insert_return_type<_Iterator,_NodeType>`.

**Dependencies**
- `<memory>`, `<optional>`, allocator traits/rebind, and container-specific friend access (`__tree`, `__hash_table`).

**Integration role**
- Shared utility enabling standard node-handle operations across tree and hash containers without exposing internals publicly.

**Risks**
- Allocator compatibility assertions in move assignment are strict; cross-container allocator mismatch can assert/fail.
- `get_allocator()` assumes non-empty optional; caller misuse on empty handle is unsafe.

**Study notes**
- Understand lifetime guarantees: handle owns exactly one detached node or empty state.
- Review how `__hash_table` and `__tree` call `__release()` after successful insertion.

---

## `sources/gaming/wine/include/msvcrt/__split_buffer`

**Purpose**
- Internal segmented-like contiguous buffer with front/back spare capacity, used to support growth/re-centering patterns (notably deque/string/vector internals).

**Important symbols / configuration**
- Core pointers: `__first_`, `__begin_`, `__end_`, `__end_cap_`.
- Capacity/spare helpers: `__front_spare()`, `__back_spare()`, `reserve`, `shrink_to_fit`.
- Mutation ops: `push_front`, `push_back`, move/emplace overloads, destruct helpers.
- Invariant checker: `__invariants()`.

**Dependencies**
- `<type_traits>`, `<algorithm>`, allocator traits, move iterators, and compressed pair allocator storage.

**Integration role**
- Provides reusable low-level buffer mechanics with efficient rebalance (moving window within allocation before reallocating).

**Risks**
- `reserve` logic is non-intuitive (`if (__n < capacity())`), easy to misread as normal vector-like reserve behavior.
- Pointer arithmetic/re-centering paths are delicate; off-by-one or move/destroy ordering bugs can corrupt memory.
- Exception handling in growth paths is partial and intentionally swallows in `shrink_to_fit`.

**Study notes**
- Follow one op end-to-end (`push_back`/`push_front`) in both “shift within buffer” and “reallocate” branches.
- Re-check destructor and move-assignment ownership transfer invariants before edits.

---

## `sources/gaming/wine/include/msvcrt/__sso_allocator`

**Purpose**
- Tiny internal allocator with one in-object fixed buffer (`_Np` elements) and heap fallback; effectively a small-size optimization allocator.

**Important symbols / configuration**
- Template `__sso_allocator<_Tp,_Np>` with `aligned_storage<sizeof(_Tp)*_Np> buf_`.
- State flag `__allocated_` tracks whether embedded buffer is currently handed out.
- `allocate`: returns internal buffer when available and `n <= _Np`, else uses `__libcpp_allocate`.
- `deallocate`: resets flag for internal buffer, frees otherwise.

**Dependencies**
- `<type_traits>`, `<new>`, libc++ allocation helpers (`__libcpp_allocate/__libcpp_deallocate`).

**Integration role**
- Used where tiny transient allocations are common and single-buffer fast path is acceptable.

**Risks**
- Not a general-purpose allocator: one embedded allocation slot only.
- Equality compares allocator object buffer addresses; unusual semantics can surprise generic allocator-aware code.
- No explicit thread-safety.

**Study notes**
- Treat as specialized optimization utility, not standards-grade interchangeable allocator behavior.

---

## `sources/gaming/wine/include/msvcrt/__std_stream`

**Purpose**
- Internal streambuf adapters binding C `FILE*` stdio to C++ iostreams with locale/codecvt conversions.

**Important symbols / configuration**
- Input buffer: `__stdinbuf<_CharT>` (`underflow`, `uflow`, `pbackfail`, locale `imbue`).
- Output buffer: `__stdoutbuf<_CharT>` (`overflow`, `xsputn`, `sync`, `imbue`).
- Conversion uses `codecvt<char_type,char,state_type>` and fixed temporary buffer size `__limit = 8`.

**Dependencies**
- `<ostream>`, `<istream>`, `__locale` (codecvt facets), `<cstdio>` (`getc`, `ungetc`, `fwrite`, `fflush`).

**Integration role**
- Connects standard streams to locale-aware encoding/decoding and stateful multibyte conversions.

**Risks**
- Hardcoded conversion buffer limit (`8`) can reject locales/encodings requiring larger units (`unsupported locale` path).
- State handling (`state_type* __st_`) is subtle; incorrect rewinds/pushback can desync conversion state.
- `pbackfail` conversion failure returns EOF, potentially surprising for callers expecting robust putback.

**Study notes**
- For encoding bugs, inspect `__always_noconv_` fast path vs codecvt partial/error loop behavior.
- Verify state preservation around partial decode in `__stdinbuf::__getchar`.

---

## `sources/gaming/wine/include/msvcrt/__string`

**Purpose**
- Internal definitions for `char_traits` specializations and string-search/hash helper routines used by `basic_string`/`string_view` internals.

**Important symbols / configuration**
- `char_traits` for generic `_CharT`, plus specializations: `char`, `wchar_t`, `char8_t`, `char16_t`, `char32_t`.
- Helper algorithms: `__str_find`, `__str_rfind`, `__str_find_first_of`, `__str_find_last_of`, `__str_find_first_not_of`, `__str_find_last_not_of`.
- Substring search core: `__search_substring`.
- Hash helper: `__do_string_hash` using `__murmur2_or_cityhash`.

**Dependencies**
- `<algorithm>`, `<cstdio>`, `<memory>`, plus libc++ debug/assert macros and compiler builtin feature checks.

**Integration role**
- Supplies low-level primitives consumed by string containers/views and stream/string formatting internals.

**Risks**
- Behavior differs by standard mode/macros (`_LIBCPP_STD_VER`, constexpr builtin availability).
- Overlap assertions in `copy` rely on debug checks; misuse in release may still produce UB in caller code.
- Unicode char trait variants are conditionally compiled; portability depends on `_LIBCPP_NO_HAS_CHAR8_T` / `_LIBCPP_HAS_NO_UNICODE_CHARS`.

**Study notes**
- When debugging search correctness, map each public string API to its corresponding `__str_*` helper.
- Builtin-vs-loop branches can affect constexpr and performance characteristics.

---

## `sources/gaming/wine/include/msvcrt/__threading_support`

**Purpose**
- Platform abstraction layer for libc++ threading primitives and operations (mutexes, condvars, thread lifecycle, TLS, once, sleep/yield).

**Important symbols / configuration**
- Backend type aliases/macros (`__libcpp_mutex_t`, `__libcpp_condvar_t`, etc.) differ by API:
  - pthread path (`_LIBCPP_HAS_THREAD_API_PTHREAD`)
  - non-pthread (Win32-like placeholders / external API path)
- ABI visibility macro: `_LIBCPP_THREAD_ABI_VISIBILITY` chooses inline vs exported functions.
- Full pthread inline implementations included when external thread library isn’t used.

**Dependencies**
- `<chrono>`, `<errno.h>`, and platform thread headers (`pthread.h`, `sched.h`) under macro control.

**Integration role**
- Foundational backend used by `__mutex_base` and other concurrency headers to keep higher-level code platform-agnostic.

**Risks**
- Extensive compile-time branching can create silent ABI/behavior differences between builds.
- Non-pthread typedef sizing depends on architecture macros; unsupported arch triggers compile error.
- Sleep/wait behavior depends on backend semantics (`nanosleep` EINTR loop, thread-id ordering assumptions).

**Study notes**
- Start with macro path resolution (`THREAD_API_EXTERNAL` vs pthread vs Win32-like).
- Verify which functions are inline in-header vs provided by external thread library for your build configuration.

