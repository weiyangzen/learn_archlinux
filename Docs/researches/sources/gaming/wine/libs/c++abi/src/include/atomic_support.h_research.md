# Research: sources/gaming/wine/libs/c++abi/src/include/atomic_support.h

Source group: `group-020016-d0bf96d25b10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/c++abi/src/include/atomic_support.h`

- **Purpose**: Provides a thin libc++abi-local wrapper around compiler atomic builtins (or plain non-atomic fallbacks) so runtime code can use a unified API for refcount and small synchronization operations.
- **Important symbols/configuration**:
  - `_LIBCXXABI_HAS_ATOMIC_BUILTINS`: feature gate based on Clang builtins or GCC version (`_GNUC_VER >= 407`).
  - `_LIBCXXABI_HAS_NO_THREADS`: forces non-threaded fallback path.
  - `enum __libcpp_atomic_order`: maps internal names to `__ATOMIC_*` memory orders when builtins are available; dummy enum otherwise.
  - Wrapper functions: `__libcpp_atomic_store`, `__libcpp_relaxed_store`, `__libcpp_atomic_load`, `__libcpp_atomic_add`, `__libcpp_atomic_exchange`, `__libcpp_atomic_compare_exchange`.
- **Dependencies**:
  - Internal config headers: `__config`, `"memory"` (comment notes `__libcpp_relaxed_load` relation).
  - Compiler builtins: `__atomic_*` family and `__ATOMIC_*` constants.
- **Integration role**:
  - Used by libc++abi internals (e.g., refcounted helper types) to avoid direct scattered builtin usage.
  - Keeps behavior selectable by build-time threading/compiler capability macros.
- **Risks / sharp edges**:
  - Non-thread fallback performs plain loads/stores and compare-exchange logic; unsafe under real concurrency.
  - Warning path says building without atomic builtins is unsupported unless no-threads; this is a portability/build-risk hotspot.
  - `__atomic_compare_exchange_n(..., true, ...)` uses weak CAS semantics, so callers must tolerate spurious failure (if relevant to call sites).
  - File duplication from libc++ noted in FIXME can cause divergence from upstream behavior/bugfixes.
- **Study notes**:
  - Verify where `_LIBCXXABI_HAS_NO_THREADS` is set in this tree; that decides correctness envelope.
  - Check call sites to ensure chosen memory orders are intentional, especially around decrement/free paths.
  - Compare against upstream libc++ copy to detect drift.

## FILE: `sources/gaming/wine/libs/c++abi/src/include/refstring.h`

- **Purpose**: Implements `__libcpp_refstring`, a small refcounted immutable C-string holder used by libc++abi runtime code (notably exception/message storage patterns).
- **Important symbols/configuration**:
  - Internal layout `_Rep_base { len, cap, count }` placed immediately before char data.
  - Helpers: `rep_from_data`, `data_from_rep` perform header/data pointer conversion.
  - Apple-specific compatibility:
    - `compute_gcc_empty_string_storage()` probes `libstdc++.6.dylib` via `dlopen`/`dlsym` for GCC empty-string singleton symbol `_ZNSs4_Rep20_S_empty_rep_storageE`.
    - `__uses_refcount()` skips refcounting when `__imp_` points at that singleton.
  - Lifecycle ops:
    - ctor allocates `sizeof(_Rep_base)+len+1`, initializes `count=0`.
    - copy/assignment increments count via `__libcpp_atomic_add(..., +1)`.
    - dtor/assignment old-value path decrements via `__libcpp_atomic_add(..., -1)` and frees when result `< 0`.
- **Dependencies**:
  - Standard headers: `<__config>`, `<stdexcept>`, `<cstddef>`, `<cstring>`.
  - Platform headers on Apple: `<dlfcn.h>`, `<mach-o/dyld.h>`.
  - Internal atomic abstraction: `"atomic_support.h"`.
- **Integration role**:
  - Encapsulates ABI-stable string storage semantics with low overhead and shared ownership.
  - Bridges compatibility with older GCC/libstdc++ empty-string storage on Apple to avoid invalid deallocation/refcounting.
- **Risks / sharp edges**:
  - `count` protocol is non-obvious: starts at `0`, deletion on decrement result `< 0`; correctness depends on this convention everywhere.
  - Assignment lacks explicit self-assignment fast path; logic appears to still balance counts, but it is subtle and worth targeted tests.
  - Apple symbol lookup depends on specific legacy symbol presence/path; failures silently fall back to normal refcount behavior.
  - Pointer arithmetic (`data - sizeof(_Rep_base)`) assumes valid internal pointer provenance; misuse from external pointers would be UB.
- **Study notes**:
  - Trace declaration of `__libcpp_refstring` class (likely in another header) to confirm invariants around `__imp_`.
  - Add/inspect tests for copy, self-assignment, destruction ordering, and Apple empty-string interop path.
  - Validate thread-safety assumptions against `atomic_support.h` build mode (threaded vs no-threads).

