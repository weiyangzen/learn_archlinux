# Research: sources/gaming/wine/libs/c++/src/include/apple_availability.h

Source group: `group-020009-1991e732c6eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/c++/src/include/apple_availability.h`
- **Purpose:** Centralizes Apple deployment-target feature gating for libc++ internals.
- **Important symbols/configuration:** Defines `_LIBCPP_USE_UTIMENSAT` and `_LIBCPP_USE_CLOCK_GETTIME` based on `__ENVIRONMENT_*_VERSION_MIN_REQUIRED__` macros.
- **Version thresholds:**  
  `utimensat`: macOS `>= 10.13` (`101300`), iOS/tvOS `>= 11.0` (`110000`), watchOS `>= 4.0` (`40000`).  
  `clock_gettime`: macOS `>= 10.12` (`101200`), iOS/tvOS `>= 10.0` (`100000`), watchOS `>= 3.0` (`30000`).
- **Dependencies:** Apple compiler predefined macros plus `__APPLE__`.
- **Integration role:** Other libc++ source paths can check these macros to decide whether to call those OS APIs.
- **Risks:** Compile-time-only gating (no runtime probing), reliance on correct min-target macros during cross-compiles, and silent feature disable if expected env macro is absent.
- **Study notes:** `#elif` chain means only one platform branch is considered; macro encoding uses integer-packed OS versions.

### `sources/gaming/wine/libs/c++/src/include/atomic_support.h`
- **Purpose:** Provides libc++ internal atomic helpers with a unified API over compiler builtins, plus a no-threads fallback.
- **Important symbols/configuration:** `_LIBCPP_HAS_ATOMIC_BUILTINS`, enum `__libcpp_atomic_order`, helpers `__libcpp_atomic_store/load/add/exchange/compare_exchange`, `__libcpp_relaxed_store`.
- **Dependencies:** `__config`, `memory`, compiler builtins (`__atomic_*`), order constants (`__ATOMIC_*`), `_GNUC_VER`, `_LIBCPP_HAS_NO_THREADS`.
- **Integration role:** Shared internal primitive for refcounting and low-level synchronization across libc++ internals (e.g., refstring count updates).
- **Risks:**  
  - If threads are enabled but builtins are unavailable, code warns that configuration is unsupported.  
  - No-thread fallback is plain loads/stores and is not concurrency-safe.  
  - `compare_exchange` uses weak CAS (`true` argument), allowing spurious failures.
- **Study notes:** Atomic add uses `__atomic_add_fetch` (returns post-add value), which affects lifetime checks in consumers.

### `sources/gaming/wine/libs/c++/src/include/config_elast.h`
- **Purpose:** Defines `_LIBCPP_ELAST` (max errno value) per platform for libc++ internal error-string/range logic.
- **Important symbols/configuration:** `_LIBCPP_ELAST` derived from `ELAST`, `__ELASTERROR`, hardcoded Linux/musl `4095`, Solaris `ESTALE`, MSVCRT `(_sys_nerr - 1)`.
- **Dependencies:** `__config`; includes `<stdlib.h>` on MSVCRT-like targets, otherwise `<errno.h>`.
- **Integration role:** Normalizes errno upper-bound knowledge for portable libc++ behavior across C libraries.
- **Risks:** Hardcoded values can drift from platform reality; unsupported ports only emit `#warning` and may remain partially configured.
- **Study notes:** Intentionally no `_LIBCPP_ELAST` on Apple/Fuchsia, indicating those platforms are handled differently by surrounding code.

### `sources/gaming/wine/libs/c++/src/include/refstring.h`
- **Purpose:** Implements `__libcpp_refstring` storage/lifetime logic using a header-prefixed char buffer and atomic refcounting.
- **Important symbols/configuration:** `_Rep_base {len, cap, count}`, `rep_from_data`, `data_from_rep`, constructors/assignment/destructor, `__uses_refcount`.
- **Dependencies:** `__config`, `<cstring>`, `<cstddef>`, `<stdexcept>`, `atomic_support.h`; Apple-only `<dlfcn.h>` and `<mach-o/dyld.h>`.
- **Integration role:** ABI-level string holder used by libc++ internals to share immutable message buffers across copies.
- **Risks:**  
  - Lifetime protocol depends on signed `count_t` and “free when decrement result < 0” convention (non-obvious, easy to misuse).  
  - Apple path relies on runtime lookup of `_ZNSs4_Rep20_S_empty_rep_storageE` in `/usr/lib/libstdc++.6.dylib`; fragile if symbol/library assumptions change.  
  - Thread-safety depends on atomic backend configuration from `atomic_support.h`.
- **Study notes:** On Apple, refcounting is skipped for the legacy GCC empty-string singleton to preserve interoperability; elsewhere `__uses_refcount()` always true.

