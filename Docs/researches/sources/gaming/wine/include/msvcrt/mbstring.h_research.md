# Research: sources/gaming/wine/include/msvcrt/mbstring.h

Source group: `group-019986-81b40106da9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/include/msvcrt/mbctype.h`
- **Purpose:** Declares low-level multibyte character classification and codepage control APIs for Wine’s MSVCRT compatibility layer.
- **Important symbols/configuration:** `_MS/_MP/_M1/_M2`, `_SBUP/_SBLOW` classification bits; `_MBC_*` byte-type constants; codepage constants `_KANJI_CP`, `_MB_CP_*`; `_getmbcp`, `_setmbcp`, `_ismbb*` family; x86-specific `_mbctype` access via `__p__mbctype()` vs external `MSVCRT_mbctype[]`.
- **Dependencies:** `corecrt.h`, `_locale_t`, `_ACRTIMP`, calling convention macros.
- **Integration role:** Provides ABI-compatible declarations used by multibyte string/locale routines and by callers expecting MSVC CRT behavior.
- **Risks:** Behavior is highly locale/codepage-dependent; architecture split (`__i386__`) can cause ABI mismatch if wrong symbol path is assumed; shared `_MBLEADTRAIL_DEFINED` guard must stay consistent with other headers.
- **Study notes:** Track where `MSVCRT_mbctype` and `_setmbcp` are implemented to understand runtime table updates and thread/global locale semantics.

## FILE: `sources/gaming/wine/include/msvcrt/mbstring.h`
- **Purpose:** Declares MSVCRT multibyte string APIs (classification, conversion, searching, comparison, mutation, tokenization, safe `_s` variants).
- **Important symbols/configuration:** `_NLSCMPERROR`; broad `_ismbc*`, `_mbs*`, `_mbsn*` API surface; `_mbccmp` macro redirecting to `_mbsncmp(...,1)`; `_MBLEADTRAIL_DEFINED` block duplicates lead/trail byte helpers.
- **Dependencies:** `corecrt.h`, `_locale_t`, `errno_t`, `size_t`, packing control via `#pragma pack(push,8)`.
- **Integration role:** Main public header for DBCS/MBCS string behavior expected by Windows applications running under Wine.
- **Risks:** Byte-count vs character-count APIs are easy to misuse; locale-sensitive comparisons can differ from Windows if backend behavior diverges; many mutating functions have classic buffer-overrun risk without `_s` usage.
- **Study notes:** Map each function family by semantics (`nb` byte-oriented vs `n` char-oriented) before touching implementations/tests.

## FILE: `sources/gaming/wine/include/msvcrt/memory`
- **Purpose:** Large libc++ `<memory>` implementation snapshot bundled under Wine’s MSVCRT include tree, covering allocators, smart pointers, uninitialized memory algorithms, pointer utilities, and atomic `shared_ptr` helpers.
- **Important symbols/configuration:** `pointer_traits`, `allocator_traits`, `allocator`; `unique_ptr`/`shared_ptr`/`weak_ptr` internals (`__shared_count`, `__shared_weak_count`, control block types); feature gating via `_LIBCPP_STD_VER`, `_LIBCPP_CXX03_LANG`, `_LIBCPP_HAS_NO_*`; internal allocation hooks `__libcpp_allocate/__libcpp_deallocate`; `owner_less`, `enable_shared_from_this`, `to_address`.
- **Dependencies:** Many libc++ internals (`__config`, `__functional_base`, `__threading_support` indirectly, type traits, atomics, tuple, iostream fwd, etc.).
- **Integration role:** Supplies C++ runtime memory abstractions used by C++ code compiled against this environment; bridges ABI behavior through libc++ macros and platform conditionals.
- **Risks:** Extremely macro/ABI-sensitive; wrong feature macro set can silently alter API/ABI; reference-count atomics and lock-based atomic `shared_ptr` paths are concurrency-critical; exception-disabled paths must be validated separately.
- **Study notes:** Focus first on allocator traits fallback logic, `unique_ptr` SFINAE constraints, and shared control-block lifecycle (`__on_zero_shared`, `__on_zero_shared_weak`) since these drive correctness and ABI stability.

## FILE: `sources/gaming/wine/include/msvcrt/memory.h`
- **Purpose:** C memory function declarations for MSVCRT-compatible C APIs.
- **Important symbols/configuration:** Declares `memchr/memcmp/memcpy/memcpy_s/memset`, Microsoft extensions `_memccpy/_memicmp/_memicmp_l`; inline aliases `memicmp` and `memccpy`; guarded by `_CRT_MEMORY_DEFINED`.
- **Dependencies:** `corecrt.h`, `_locale_t`, `errno_t`.
- **Integration role:** Lightweight C-facing compatibility header consumed by both C and C++ code expecting CRT memory APIs and MS extensions.
- **Risks:** Name aliasing can mask portability issues; `_memicmp` locale/case-folding behavior may vary by implementation details.
- **Study notes:** Verify where `_memicmp_l` locale rules come from and how they align with Windows behavior.

## FILE: `sources/gaming/wine/include/msvcrt/mutex`
- **Purpose:** libc++ `<mutex>` implementation with mutex classes, lock algorithms, `scoped_lock`, and `call_once`.
- **Important symbols/configuration:** `recursive_mutex`, `timed_mutex`, `recursive_timed_mutex`; generic `try_lock`/`lock` deadlock-avoidance loops; C++17 `scoped_lock`; `once_flag` and `call_once` plumbing via `__call_once`; compiled out under `_LIBCPP_HAS_NO_THREADS`.
- **Dependencies:** `__mutex_base`, `__threading_support`, `functional`, `memory`, `tuple` (non-C++03), `version`.
- **Integration role:** Core synchronization primitives for C++ standard library behavior in this toolchain/runtime.
- **Risks:** Threading behavior depends on backend `__libcpp_*` primitives; busy-yield lock algorithm can have fairness/perf tradeoffs; `call_once` correctness depends on atomic state and backend `__call_once`.
- **Study notes:** Inspect corresponding source definitions for constructors/destructors and backend mutex ops to validate platform mapping and error handling.

## FILE: `sources/gaming/wine/include/msvcrt/new`
- **Purpose:** libc++ `<new>` header declaring allocation exceptions/types and global `new/delete` overload sets with feature gating for aligned/sized deallocation.
- **Important symbols/configuration:** `std::nothrow_t`, `bad_alloc`, `bad_array_new_length`, `new_handler`; `align_val_t` when available; macros `_LIBCPP_HAS_NO_*_DEALLOCATION`, `_LIBCPP_DEFER_NEW_TO_VCRUNTIME`; helper internals `__libcpp_allocate`, `__libcpp_deallocate`, `launder`.
- **Dependencies:** `__config`, `exception`, `type_traits`, `cstddef`, `version`, optional `<new.h>` on Microsoft ABI path.
- **Integration role:** Defines global allocation ABI and internal allocation helpers used by other headers (notably allocator logic in `<memory>`).
- **Risks:** Mismatch between compiler builtins and declared overload availability can break ODR/ABI; aligned and sized delete feature negotiation is subtle; exception-disabled mode changes failure paths.
- **Study notes:** Correlate feature macros with build config to ensure the actual operator new/delete set matches compiler expectations.

## FILE: `sources/gaming/wine/include/msvcrt/new.h`
- **Purpose:** Thin MSVCRT-style wrapper header exposing C++ new runtime definitions.
- **Important symbols/configuration:** Include guard `_INC_NEW`; includes `corecrt.h` and `vcruntime_new.h`; no direct declarations here.
- **Dependencies:** `corecrt.h`, `vcruntime_new.h`.
- **Integration role:** Compatibility entrypoint for code including `<new.h>` in MSVC style, delegating to vcruntime definitions.
- **Risks:** Entire behavior is delegated; correctness depends on included `vcruntime_new.h` compatibility with the rest of Wine’s CRT headers.
- **Study notes:** Check include-order interactions with libc++ `<new>` and potential duplicate/new-handler symbol exposure.

## FILE: `sources/gaming/wine/include/msvcrt/numeric`
- **Purpose:** libc++ `<numeric>` algorithms implementation (accumulate/reduce/inner_product/scans/iota/gcd/lcm).
- **Important symbols/configuration:** C++17-gated algorithms via `_LIBCPP_STD_VER > 14`; helper `__abs` and recursive `__gcd`; overflow assertion in `lcm`; functional defaults (`plus`, `multiplies`).
- **Dependencies:** `__config`, `iterator`, `limits`, `functional`, `version`.
- **Integration role:** Provides header-only numeric algorithms used throughout C++ code; behavior tracks selected C++ standard level macros.
- **Risks:** `lcm` overflow guarded by `_LIBCPP_ASSERT` (may be compiled out in some builds); template constraints reject `bool` for `gcd/lcm`; runtime semantics depend on iterator/value types and user-provided operations.
- **Study notes:** For compatibility work, verify C++ standard level gates and test edge cases around signed minimum values, overflow, and scan initial-value semantics.

