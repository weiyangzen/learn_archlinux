# Research: sources/gaming/wine/libs/c++/src/support/runtime/exception_pointer_unimplemented.ipp

Source group: `group-020010-1081c746e041`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_fallback.ipp`

- **Purpose**: Fallback runtime implementation for core `std` exception/termination APIs when platform-specific runtimes do not provide them.
- **Important symbols/config**:  
  - Static handlers: `__terminate_handler`, `__unexpected_handler` (`_LIBCPP_SAFE_STATIC`).  
  - APIs: `set_unexpected/get_unexpected/unexpected`, `set_terminate/get_terminate/terminate`.  
  - Exception types: `exception`, `bad_exception`, `bad_alloc`, `bad_array_new_length`, `bad_cast`, `bad_typeid` (`what()` strings + trivial ctors/dtors).  
  - Guards: `__EMSCRIPTEN__`, `_LIBCPP_NO_EXCEPTIONS`.
- **Dependencies**: libc++ atomic helpers (`__libcpp_atomic_exchange/load`), C stdio/abort (`fprintf`, `::abort`), handler typedefs/macros from libc++ headers.
- **Integration role**: Baseline ABI surface for exception behavior; used where no stronger backend (e.g., libc++abi/MSVC/glibcxx bridge) is selected.
- **Risks**:  
  - `uncaught_exceptions()` is explicitly unimplemented and aborts; `uncaught_exception()` therefore unusable here.  
  - Runtime abort on unexpected handler contract violations (return/throw), which is correct but hard-fail behavior.
- **Study notes**: Check where defaults for `__terminate_handler`/`__unexpected_handler` are initialized; this file assumes valid callable handlers.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_glibcxx.ipp`

- **Purpose**: Minimal glue for libstdc++/libsupc++ targets (`__GLIBCXX__`) where most exception runtime pieces come externally.
- **Important symbols/config**: Compile-time gate `#ifndef __GLIBCXX__ #error`; defines only default constructors for `bad_alloc`, `bad_array_new_length`, `bad_cast`, `bad_typeid`.
- **Dependencies**: Relies on glibcxx/libsupc++ for full exception runtime and vtables.
- **Integration role**: Avoids duplicate full implementations; supplies only required constructor definitions for ABI/link completeness.
- **Risks**: Very thin file; wrong target macro selection will fail build immediately.
- **Study notes**: Read with the selection logic that chooses this `.ipp` to confirm no symbol overlap with other exception runtime units.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_libcxxabi.ipp`

- **Purpose**: libc++abi-specific implementation of uncaught-exception query APIs.
- **Important symbols/config**:  
  - Guard: `_LIBCPPABI_VERSION` required.  
  - `uncaught_exception()` implemented via `uncaught_exceptions() > 0`.  
  - Version split: `_LIBCPPABI_VERSION > 1001` uses `__cxa_uncaught_exceptions()`, else legacy `__cxa_uncaught_exception()`.
- **Dependencies**: Itanium C++ ABI entry points from libc++abi.
- **Integration role**: Provides standards-era compatibility (`bool` + count APIs) while adapting to old/new libc++abi symbols.
- **Risks**: Version macro mismatch could route to wrong ABI call in unusual toolchain combinations.
- **Study notes**: Good reference for transition from deprecated `uncaught_exception()` to count-based API.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_libcxxrt.ipp`

- **Purpose**: libcxxrt-targeted exception fragment where libcxxrt already provides most runtime behavior.
- **Important symbols/config**: Guard `LIBCXXRT`; defines `bad_exception::~bad_exception()` and `bad_exception::what()`.
- **Dependencies**: libcxxrt-provided exception runtime for remaining symbols.
- **Integration role**: Fills only missing `bad_exception` pieces to satisfy libc++ expectations without duplicating libcxxrt internals.
- **Risks**: Narrow file; ABI drift in `bad_exception` expectations would surface as link/ODR issues.
- **Study notes**: Compare with fallback/MSVC variants to see which exception-class members are delegated vs locally defined.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_msvc.ipp`

- **Purpose**: MSVC-ABI implementation of exception handler APIs and selected exception-class definitions.
- **Important symbols/config**:  
  - Guard: `_LIBCPP_ABI_MICROSOFT`.  
  - Handler bridge: `set_unexpected/get_unexpected`, `set_terminate/get_terminate` mapped to CRT functions (`::set_...`, `::_get_...`).  
  - `terminate()` enforces no-return/no-throw handler contract.  
  - `uncaught_exceptions()` uses `__uncaught_exceptions()`.  
  - `_LIBCPP_NO_VCRUNTIME` toggles local definitions of core exception classes.
- **Dependencies**: MSVC CRT/ABI functions, stdio/abort, libc++ config macros.
- **Integration role**: Primary Windows/MSVC runtime adapter for libc++ behavior compatibility.
- **Risks**:  
  - Behavior depends on CRT availability and `_LIBCPP_NO_VCRUNTIME` mode.  
  - Hard aborts on contract violations remain intentional but strict.
- **Study notes**: Key file for understanding libc++ on Windows split between VCRuntime-provided vs libc++-provided exception class symbols.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_pointer_cxxabi.ipp`

- **Purpose**: `std::exception_ptr`/`nested_exception` implementation for dependent EH ABI targets (libc++abi/libcxxrt style).
- **Important symbols/config**:  
  - Guard: `HAVE_DEPENDENT_EH_ABI`.  
  - Refcount management: `__cxa_increment_exception_refcount`, `__cxa_decrement_exception_refcount`.  
  - Capture/rethrow: `current_exception()` via `__cxa_current_primary_exception()`, `rethrow_exception()` via `__cxa_rethrow_primary_exception()`.  
  - `nested_exception::rethrow_nested()` terminates on null pointer.
- **Dependencies**: Itanium C++ ABI exception pointer primitives.
- **Integration role**: Canonical EH-pointer path when low-level ABI exports primary-exception refcount APIs.
- **Risks**: Correct lifetime depends entirely on ABI refcount contract; null-pointer rethrow path intentionally terminates.
- **Study notes**: Assignment order (inc new then dec old) prevents premature destruction; important for exception ownership correctness.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_pointer_glibcxx.ipp`

- **Purpose**: Workaround implementation of `std::exception_ptr` on libsupc++ where dependent EH ABI primitives are not exported.
- **Important symbols/config**:  
  - Reuses/hijacks `std::__exception_ptr::exception_ptr` ABI-stable ctor/assign/dtor via `reinterpret_cast`.  
  - Reuses `rethrow_exception(__exception_ptr::exception_ptr)` for actual throw.
- **Dependencies**: Internal-but-stable libsupc++ `std::__exception_ptr::exception_ptr` layout/ABI.
- **Integration role**: Compatibility bridge enabling libc++ `exception_ptr` semantics atop glibcxx/libsupc++ limitations.
- **Risks**:  
  - Relies on layout/ABI assumptions across library versions.  
  - Heavy `reinterpret_cast`/placement-new technique is fragile if upstream ABI ever changes.
- **Study notes**: This is an intentional ABI interop hack; high-value area for regression testing across compiler/libstdc++ updates.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_pointer_msvc.ipp`

- **Purpose**: MSVC-CRT backed implementation of `exception_ptr` and `nested_exception`.
- **Important symbols/config**:  
  - Uses CRT helpers: `__ExceptionPtrCreate/Destroy/Copy/Assign/Compare/ToBool/Swap/CurrentException/Rethrow/CopyException`.  
  - Provides full value semantics (`copy`, `assign`, `operator bool`, `operator==`, `swap`).  
  - `rethrow_exception()` delegates to CRT noreturn rethrow.
- **Dependencies**: MSVC CRT exception pointer API symbols (`_LIBCPP_CRT_FUNC` declarations).
- **Integration role**: Complete Windows ABI-conformant backend for exception pointer operations in libc++.
- **Risks**: Tight coupling to CRT symbol availability/signatures; mismatch causes link/runtime failures.
- **Study notes**: `operator=(nullptr_t)` implemented through dummy object + assign, mirroring opaque-handle design.

## `sources/gaming/wine/libs/c++/src/support/runtime/exception_pointer_unimplemented.ipp`

- **Purpose**: Stub fallback for platforms without usable `exception_ptr` backend.
- **Important symbols/config**: Most operations emit compile-time warnings and abort at runtime (`exception_ptr` dtor/copy/assign, `current_exception`, `rethrow_exception`, `nested_exception::rethrow_nested`).
- **Dependencies**: stdio/abort only.
- **Integration role**: Explicit fail-fast placeholder preventing silent misbehavior when EH pointer support is absent.
- **Risks**: Any runtime use is fatal; even copy/destroy paths abort, so latent usage can crash unexpectedly.
- **Study notes**: Presence indicates incomplete port; prioritize replacing with platform-specific backend before production use.

## `sources/gaming/wine/libs/c++/src/support/runtime/new_handler_fallback.ipp`

- **Purpose**: Fallback storage/access for global `std::new_handler`.
- **Important symbols/config**: `_LIBCPP_SAFE_STATIC static std::new_handler __new_handler`; `set_new_handler()`/`get_new_handler()` via atomic exchange/load.
- **Dependencies**: libc++ atomic wrappers and `new_handler` type definitions.
- **Integration role**: Provides thread-safe global new-handler management where runtime does not supply its own implementation.
- **Risks**: Correctness depends on external initialization/default semantics of `__new_handler`.
- **Study notes**: Small but central to allocation failure policy; verify linkage with `operator new` failure path in surrounding runtime.

