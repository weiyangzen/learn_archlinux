# Research: sources/gaming/wine/libs/c++abi/src/cxa_exception_storage.cpp

Source group: `group-020014-ac4e88be37d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/c++abi/src/abort_message.cpp`
- Purpose: Central fatal-path reporter that logs a formatted message, then unconditionally calls `abort()`.
- Important symbols/configuration: `abort_message(...)`; platform branches via `__APPLE__`, `__BIONIC__`, `__ANDROID_API__`, `NDEBUG`, `LIBCXXABI_BAREMETAL`.
- Dependencies: stdio/varargs, Apple `CRSetCrashLogMessage`, Android `android_set_abort_message`, `syslog`, fallback `__assert2` on old Android.
- Integration role: Shared by termination, handler, TLS, and guard code to emit diagnostics before process death.
- Risks: `vasprintf` allocation result is unchecked and never freed (acceptable only because process aborts); output behavior varies by platform/API level.
- Study notes: This is the key sink for all “should never happen” states in libc++abi.

## `sources/gaming/wine/libs/c++abi/src/abort_message.h`
- Purpose: C-linkage declaration for `abort_message` with visibility/noreturn attributes.
- Important symbols/configuration: `_LIBCXXABI_HIDDEN`, `_LIBCXXABI_NORETURN`, `__attribute__((format(printf,1,2)))`.
- Dependencies: `cxxabi.h` for ABI macros.
- Integration role: Included by all runtime components needing fatal diagnostics.
- Risks: ABI/signature mismatch would be catastrophic due to varargs and noreturn semantics.
- Study notes: Format attribute gives compile-time printf-style checking.

## `sources/gaming/wine/libs/c++abi/src/cxa_aux_runtime.cpp`
- Purpose: Implements Itanium ABI auxiliary throw helpers.
- Important symbols/configuration: `__cxa_bad_cast`, `__cxa_bad_typeid`, `__cxa_throw_bad_array_new_length`; behavior gated by `_LIBCXXABI_NO_EXCEPTIONS`.
- Dependencies: `<new>`, `<typeinfo>`, `cxxabi.h`.
- Integration role: Called by compiler-generated code for failed RTTI/array-new checks.
- Risks: In no-exception builds these terminate immediately, changing user-visible behavior.
- Study notes: Very small but hot ABI surface.

## `sources/gaming/wine/libs/c++abi/src/cxa_default_handlers.cpp`
- Purpose: Defines default `terminate`/`unexpected` handlers and installs global handler pointers.
- Important symbols/configuration: `demangling_terminate_handler`, `demangling_unexpected_handler`, globals `__cxa_terminate_handler`, `__cxa_unexpected_handler`; optional `LIBCXXABI_SILENT_TERMINATE`.
- Dependencies: exception internals (`cxa_exception.hpp`, `private_typeinfo.h`, `__cxa_demangle`), atomic support.
- Integration role: Supplies initial handler behavior used by `std::terminate`/`std::unexpected` flow.
- Risks: Uses global static `cause` string (shared mutable state); diagnostic path complexity around dependent/foreign exceptions.
- Study notes: Demangles thrown type and includes `what()` when catchable as `std::exception`.

## `sources/gaming/wine/libs/c++abi/src/cxa_demangle.cpp`
- Purpose: Implements `__cxa_demangle` using Itanium demangler with local allocator and no exceptions.
- Important symbols/configuration: `__cxa_demangle`, status codes (`-3/-2/-1/0`), `BumpPointerAllocator`, `DefaultAllocator`, `_LIBCPP_NO_EXCEPTIONS`.
- Dependencies: `demangle/ItaniumDemangle.h`, output stream helpers from demangler support.
- Integration role: Used by diagnostics (notably terminate reporting) and external ABI consumers.
- Risks: Allocation failures call `std::terminate` in internal allocator growth paths; partial divergence note (“Code beyond this point should not be synchronized with LLVM”).
- Study notes: `parse_discriminator` is parsed-but-ignored; output buffer initialization via `initializeOutputStream`.

## `sources/gaming/wine/libs/c++abi/src/cxa_exception.cpp`
- Purpose: Core exception object lifecycle and catch/rethrow/reference-count runtime for Itanium ABI.
- Important symbols/configuration: `__cxa_allocate_exception/free`, `__cxa_throw`, `__cxa_begin_catch/end_catch`, `__cxa_rethrow`, `__cxa_current_primary_exception`, `__cxa_rethrow_primary_exception`; ARM EHABI and SJLJ branches.
- Dependencies: `cxa_exception.hpp`, `cxa_handlers.hpp`, `fallback_malloc`, unwind APIs, atomic support.
- Integration role: Central bridge between compiler-emitted EH code, unwind library, and handler machinery.
- Risks: Highly layout-sensitive pointer arithmetic; subtle native vs foreign exception paths; ARM-specific cleanup assembly path.
- Study notes: `referenceCount` drives `exception_ptr` semantics and dependent exception lifetime.

## `sources/gaming/wine/libs/c++abi/src/cxa_exception.hpp`
- Purpose: Declares internal EH data structures/constants and helper APIs.
- Important symbols/configuration: `kOurExceptionClass`/`kOurDependentExceptionClass`, `__cxa_exception`, `__cxa_dependent_exception`, `__cxa_eh_globals`; LP64/ARM conditional layout.
- Dependencies: `<exception>`, `cxxabi.h`, `unwind.h`.
- Integration role: Contract shared by exception runtime, personality, handlers, and storage.
- Risks: Binary layout must exactly match ABI/unwinder expectations; comments explicitly note required struct matching.
- Study notes: `__cxa_dependent_exception` intentionally mirrors `__cxa_exception` with `primaryException` field substitution.

## `sources/gaming/wine/libs/c++abi/src/cxa_exception_storage.cpp`
- Purpose: Provides per-thread storage for `__cxa_eh_globals`.
- Important symbols/configuration: `__cxa_get_globals`, `__cxa_get_globals_fast`; modes: no-threads, `thread_local`, or manual TLS key path.
- Dependencies: `__threading_support`, `fallback_malloc`, `abort_message`.
- Integration role: Required by virtually all EH entrypoints for caught/uncaught stacks.
- Risks: TLS initialization failures are fatal; manual TLS mode depends on one-time init correctness.
- Study notes: `__cxa_get_globals_fast` may return null until first allocation by design (extension used elsewhere).

## `sources/gaming/wine/libs/c++abi/src/cxa_guard.cpp`
- Purpose: Implements guard variables for thread-safe initialization of function-local statics.
- Important symbols/configuration: `__cxa_guard_acquire/release/abort`, platform-dependent `guard_type`/lock encoding, no-thread fast path.
- Dependencies: `__threading_support`, `abort_message`, ABI config macros.
- Integration role: Used by compiler-generated static local initialization code.
- Risks: Deadlock detection/ownership logic differs on Apple vs others; strict reentrancy constraints noted in file comments.
- Study notes: Encodes initialized bit and lock state in guard object bytes, with ABI/endianness handling.

## `sources/gaming/wine/libs/c++abi/src/cxa_handlers.cpp`
- Purpose: Implements standard handler APIs (`get/set/execute` for terminate/unexpected/new).
- Important symbols/configuration: `std::__terminate`, `std::__unexpected`, `std::terminate`, `std::unexpected`, `__cxa_new_handler`.
- Dependencies: `cxa_handlers.hpp`, `cxa_exception.hpp`, `abort_message`, atomics.
- Integration role: Runtime control point for user-installed handlers and default fatal behavior.
- Risks: Misbehaving handlers (return/throw) escalate to `abort_message`; behavior differs with `_LIBCXXABI_NO_EXCEPTIONS`.
- Study notes: `std::terminate` prefers current exception’s stored terminate handler when native exception is active.

## `sources/gaming/wine/libs/c++abi/src/cxa_handlers.hpp`
- Purpose: Internal declarations for handler globals and helper entrypoints.
- Important symbols/configuration: extern globals `__cxa_terminate_handler`, `__cxa_unexpected_handler`, `__cxa_new_handler`; hidden `std::__terminate`/`std::__unexpected`.
- Dependencies: `<exception>`, `__cxxabi_config.h`.
- Integration role: Shared header tying handler implementation to exception/runtime modules.
- Risks: Globals are plain function pointers (comment notes future atomic variable migration intent).
- Study notes: ABI intentionally preserved even if internal storage model changes.

## `sources/gaming/wine/libs/c++abi/src/cxa_personality.cpp`
- Purpose: Implements `__gxx_personality_v0` (and variants) for LSDA parsing, handler matching, and unwind phase control.
- Important symbols/configuration: DWARF decoding helpers (`readULEB128`, `readEncodedPointer`), `scan_eh_tab`, `set_registers`, `__cxa_call_unexpected`; ARM EHABI and SEH/SJLJ branches.
- Dependencies: unwind interfaces, `cxa_exception.hpp`, `private_typeinfo.h`, handler helpers.
- Integration role: Core decision engine used by unwinder during phase 1/2 exception propagation.
- Risks: Complex state machine with many fatal paths on malformed tables; architecture- and unwinder-specific behavior is easy to regress.
- Study notes: Caches phase-1 results in exception header (or ARM barrier cache) to accelerate/validate phase-2.

## `sources/gaming/wine/libs/c++abi/src/cxa_thread_atexit.cpp`
- Purpose: Implements `__cxa_thread_atexit`; uses libc hook when available, otherwise fallback destructor registry.
- Important symbols/configuration: `HAVE___CXA_THREAD_ATEXIT_IMPL`, fallback `DtorList`, TLS key `dtors_key`, `DtorsManager`.
- Dependencies: `__threading_support`, `abort_message`, libc++abi guard/atexit behavior indirectly.
- Integration role: Ensures thread-local object destructors run at thread/program teardown.
- Risks: Fallback explicitly documents ordering and `dlclose` limitations; `dso_symbol` ignored in fallback mode.
- Study notes: Main-thread TLS dtors are forced via static manager destructor in fallback path.

## `sources/gaming/wine/libs/c++abi/src/cxa_vector.cpp`
- Purpose: Implements ABI array new/delete helper routines with exception-safe construction/destruction.
- Important symbols/configuration: `__cxa_vec_new/new2/new3`, `__cxa_vec_ctor/dtor/cleanup`, `__cxa_vec_delete/delete2/delete3`, cookie helpers.
- Dependencies: `cxxabi.h`, `std::terminate`.
- Integration role: Used by compiler/runtime for array allocation and cleanup semantics.
- Risks: Cookie/padding correctness is critical; destructor-throws path uses terminate guards and is subtle.
- Study notes: RAII helper classes (`st_heap_block*`, `st_cxa_cleanup`, `st_terminate`) encode failure guarantees.

## `sources/gaming/wine/libs/c++abi/src/cxa_virtual.cpp`
- Purpose: Defines traps for invalid virtual dispatch targets.
- Important symbols/configuration: `__cxa_pure_virtual`, `__cxa_deleted_virtual`, both noreturn.
- Dependencies: `abort_message`.
- Integration role: Called by compiler-generated stubs when pure/deleted virtual function is invoked.
- Risks: Always fatal; message quality depends on abort path.
- Study notes: Minimal but important diagnostics for UB-like control flow.

## `sources/gaming/wine/libs/c++abi/src/fallback_malloc.cpp`
- Purpose: Emergency allocator/free used when normal allocation APIs fail.
- Important symbols/configuration: fixed heap (`HEAP_SIZE=512`), freelist `heap_node`, `__aligned_malloc_with_fallback`, `__calloc_with_fallback`, `__aligned_free_with_fallback`, `__free_with_fallback`.
- Dependencies: `__threading_support`, platform aligned allocation APIs.
- Integration role: Supports critical runtime paths (EH globals/exception allocation) under OOM or limited environments.
- Risks: Tiny fixed pool can exhaust quickly; fragmentation sensitivity; intended as last resort only.
- Study notes: Uses mutex (or no-op) and offset-based freelist metadata to minimize overhead.

## `sources/gaming/wine/libs/c++abi/src/fallback_malloc.h`
- Purpose: Declares fallback allocation/free interfaces.
- Important symbols/configuration: hidden functions for aligned/non-aligned alloc/free and calloc fallback.
- Dependencies: `__cxxabi_config.h`.
- Integration role: Included by exception storage/allocation code that must avoid hard failure loops.
- Risks: Misuse outside intended critical paths may hide memory pressure bugs.
- Study notes: API is intentionally small and internal.

## `sources/gaming/wine/libs/c++abi/src/private_typeinfo.cpp`
- Purpose: Implements RTTI internals for catch matching and `__dynamic_cast`.
- Important symbols/configuration: `is_equal` (with Windows/name-compare behavior), `can_catch` across typeinfo classes, `__dynamic_cast`, extensive search helpers over inheritance DAG.
- Dependencies: `private_typeinfo.h`, optional `_LIBCXX_DYNAMIC_FALLBACK` + syslog/abort.
- Integration role: Used by personality/catch logic and runtime `dynamic_cast`.
- Risks: Algorithmic complexity and pointer-adjustment correctness are fragile, especially with multiple/virtual inheritance.
- Study notes: `_LIBCXX_DYNAMIC_FALLBACK` is a compatibility mode for visibility/type_info duplication issues.

## `sources/gaming/wine/libs/c++abi/src/private_typeinfo.h`
- Purpose: Declares internal RTTI class hierarchy and dynamic-cast search state.
- Important symbols/configuration: `__shim_type_info` and derived classes, `__dynamic_cast_info`, path enums (`public_path`, etc.), pointer/member-pointer flag masks.
- Dependencies: `typeinfo`, ABI config, cstddef.
- Integration role: Shared contract for RTTI matching and cast traversal implementation.
- Risks: Virtual layout and flag semantics are ABI-critical; many methods assume strict object model invariants.
- Study notes: Distinguishes “search above dst” vs “search below dst” to optimize cast disambiguation.

## `sources/gaming/wine/libs/c++abi/src/stdlib_exception.cpp`
- Purpose: Provides core standard exception class methods (`what()`, dtors) for `exception`, `bad_exception`, `bad_alloc`, `bad_array_new_length`.
- Important symbols/configuration: `_LIBCPP_BUILDING_LIBRARY`.
- Dependencies: `<new>`, `<exception>`.
- Integration role: Supplies canonical message strings and vtable-bearing definitions.
- Risks: Message text is fixed literals; ABI expectations around symbol presence are important.
- Study notes: Straightforward definitions, no allocation or dynamic behavior.

## `sources/gaming/wine/libs/c++abi/src/stdlib_new_delete.cpp`
- Purpose: Implements global `new/delete` operators (including nothrow, sized, aligned) as weak symbols.
- Important symbols/configuration: `_LIBCXXABI_WEAK`, `_THROW_BAD_ALLOC`, `_NOEXCEPT`, `_LIBCPP_HAS_NO_LIBRARY_ALIGNED_ALLOCATION`, `_LIBCXXABI_NO_EXCEPTIONS`.
- Dependencies: libc++ handler APIs (`std::get_new_handler()`), malloc/free, posix_memalign or `_aligned_malloc`.
- Integration role: Default allocator entrypoints for programs unless overridden by strong definitions.
- Risks: Retry loops depend on well-behaved `new_handler`; no-exceptions mode returns null on persistent failure.
- Study notes: Weak linkage intentionally allows user override while preserving ABI defaults.

## `sources/gaming/wine/libs/c++abi/src/stdlib_stdexcept.cpp`
- Purpose: Defines virtual destructors and `what()` for `logic_error`/`runtime_error` families.
- Important symbols/configuration: uses `std::__libcpp_refstring` storage (`__imp_`).
- Dependencies: `include/refstring.h`, `<stdexcept>`, `<new>`.
- Integration role: Backing implementation for standard `<stdexcept>` exception types.
- Risks: Relies on refstring ABI layout (`static_assert` checks size compatibility).
- Study notes: Derived classes mostly only need destructor out-of-line definitions; `what()` returns shared string storage.

## `sources/gaming/wine/libs/c++abi/src/stdlib_typeinfo.cpp`
- Purpose: Defines `type_info` destructor and `bad_cast`/`bad_typeid` constructors, destructors, and `what()`.
- Important symbols/configuration: standard RTTI exception text literals.
- Dependencies: `<typeinfo>`.
- Integration role: Completes runtime typeinfo/RTTI exception symbol set.
- Risks: Small file but ABI-visible symbols are mandatory for linkage/runtime correctness.
- Study notes: No special platform conditionals here; pure baseline definitions.

