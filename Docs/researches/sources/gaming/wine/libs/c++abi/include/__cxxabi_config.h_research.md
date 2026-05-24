# Research: sources/gaming/wine/libs/c++abi/include/__cxxabi_config.h

Source group: `group-020013-054c998905fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/c++abi/include/__cxxabi_config.h`

- **Purpose:** Central compile-time configuration header for libc++abi ABI visibility/attributes, platform EH mode, weak symbol behavior, and selective sanitizer annotations.
- **Important symbols/configuration:**
  - `_LIBCXXABI_ARM_EHABI`: enabled on ARM when not using SJLJ, ARM DWARF EH, or SEH.
  - Visibility/export macros: `_LIBCXXABI_HIDDEN`, `_LIBCXXABI_DATA_VIS`, `_LIBCXXABI_FUNC_VIS`, `_LIBCXXABI_TYPE_VIS`.
  - `_LIBCXXABI_WEAK`: weak attribute on non-Windows; empty on Windows.
  - `_LIBCXXABI_COMPILER_CLANG` and `_LIBCXXABI_NO_CFI` (uses `__no_sanitize__("cfi")` when available).
  - Fallback definition of `__has_attribute` for non-Clang-like compilers.
- **Dependencies:** Relies on compiler predefined macros (`__arm__`, `_WIN32`, `__clang__`, etc.) and attribute support; no external headers included.
- **Integration role:** Included by ABI-facing headers (e.g., `cxxabi.h`) so exported runtime symbols get correct linkage/visibility across shared/static builds and OS toolchains.
- **Risks:**
  - Incorrect `_LIBCXXABI_BUILDING_LIBRARY` or `_LIBCXXABI_DISABLE_VISIBILITY_ANNOTATIONS` settings can break DLL/shared-library symbol exposure.
  - ARM EH mode auto-detection can mismatch toolchain/runtime expectations if build flags are inconsistent.
  - `_LIBCXXABI_NO_CFI` behavior differs by compiler support; security/perf expectations may diverge across builds.
- **Study notes:** This file is mostly ABI surface plumbing; track it whenever investigating missing symbols, cross-platform linkage failures, or EH ABI mismatches.

## FILE: `sources/gaming/wine/libs/c++abi/include/cxxabi.h`

- **Purpose:** Public C++ ABI runtime interface declarations (Itanium-style plus platform/vendor extensions) used by compiler-generated code and C++ runtime libraries.
- **Important symbols/configuration:**
  - `_LIBCPPABI_VERSION 1002` and `_LIBCXXABI_NORETURN`.
  - Core exception APIs: `__cxa_allocate_exception`, `__cxa_throw`, `__cxa_begin_catch`, `__cxa_end_catch`, `__cxa_rethrow`, `__cxa_current_exception_type`.
  - ARM EHABI-specific cleanup hooks: `__cxa_begin_cleanup`, `__cxa_end_cleanup`.
  - Guard variable APIs for local static initialization: `__cxa_guard_acquire/release/abort` with ARM `uint32_t*` vs non-ARM `uint64_t*`.
  - Array new/delete helper family: `__cxa_vec_new*`, `__cxa_vec_delete*`, ctor/dtor/cleanup helpers.
  - Process/thread teardown hooks: `__cxa_atexit`, `__cxa_finalize`, Linux/Fuchsia `__cxa_thread_atexit`.
  - Demangler entrypoint: `__cxa_demangle`.
  - Apple exception_ptr/uncaught extensions.
  - Namespace alias `abi = __cxxabiv1`.
- **Dependencies:** Includes `<stddef.h>`, `<stdint.h>`, and `__cxxabi_config.h`; references `std::type_info` forward declaration and depends on matching runtime implementations in libc++abi/libsupc++-compatible objects.
- **Integration role:** Contract between generated C++ code, unwinder, standard library, and C++ ABI runtime; symbol signatures here must exactly match linked runtime binaries.
- **Risks:**
  - ABI break risk if signatures/attributes drift from implementation or from compiler expectations.
  - Platform-conditional declarations (ARM, Linux/Fuchsia, Windows visibility) can cause unresolved symbols if build targets/runtime features disagree.
  - Mixing runtimes (e.g., different libc++abi/libstdc++ versions) can fail at exception handling or static-init/destructor paths.
- **Study notes:** Treat as a stable ABI boundary, not normal API surface. For debugging crashes in throw/catch/static init or TLS destructor behavior, map failure points to these `__cxa_*` entrypoints first.

