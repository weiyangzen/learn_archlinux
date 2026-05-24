# Research: sources/gaming/wine/dlls/vcruntime140/typeinfo_root.cpp

Source group: `group-019588-239b6fb5ca8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vcruntime140/Makefile.in`
- **Purpose:** Declares the Wine module build for `vcruntime140.dll` and its import library.
- **Important symbols/configuration:** `MODULE = vcruntime140.dll`, `IMPORTLIB = vcruntime140`, `SOURCES` list (`init_thread.c`, `misc.c`, `new.cpp`, `typeinfo.c`, `typeinfo_root.cpp`).
- **Dependencies:** Relies on Wine’s DLL build system conventions; source list determines compiled objects in this DLL.
- **Integration role:** Central wiring point that defines which local runtime shims/overrides are actually shipped in this runtime DLL.
- **Risks:** Missing/extra source entries can silently drop required exports or create ABI drift against MSVC expectations.
- **Study notes:** Treat this as the authoritative inclusion map before investigating symbol behavior elsewhere.

## `sources/gaming/wine/dlls/vcruntime140/init_thread.c`
- **Purpose:** Implements thread-safe static-initialization helper routines used by MSVC-style runtime init semantics.
- **Important symbols/configuration:** `init_lock` (`SRWLOCK`), `init_cv` (`CONDITION_VARIABLE`), global `_Init_global_epoch`, TLS `__thread _Init_thread_epoch`, and exported helpers `_Init_thread_lock/unlock/wait/notify/header/footer/abort`.
- **Dependencies:** Windows sync APIs (`AcquireSRWLockExclusive`, `SleepConditionVariableSRW`, `WakeAllConditionVariable`), gated by `#ifdef __WINE_PE_BUILD`.
- **Integration role:** Provides low-level one-time-init coordination for C++ static locals and epoch tracking compatible with vcruntime behavior.
- **Risks:** Correctness depends on exact state protocol for `*once` (`0`, `-1`, initialized epoch). Any mismatch can deadlock or double-initialize.
- **Study notes:** The `header/footer/abort` triad is the key state machine; review alongside compiler-emitted init guards when debugging static-init races.

## `sources/gaming/wine/dlls/vcruntime140/misc.c`
- **Purpose:** Hosts small vcruntime entrypoints not forwarded to `ucrtbase`, including telemetry stubs and thin wrappers.
- **Important symbols/configuration:** `WINE_DEFAULT_DEBUG_CHANNEL(vcruntime)`, `__telemetry_main_invoke_trigger`, `__telemetry_main_return_trigger` (both `FIXME`), `__vcrt_InitializeCriticalSectionEx` wrapper, `__uncaught_exceptions` via `__processing_throw`.
- **Dependencies:** `windows.h`, Wine debug macros, external `__processing_throw()` (imported/forwarded runtime internals).
- **Integration role:** Fills compatibility gaps so apps expecting these symbols can link and run, even when behavior is minimal.
- **Risks:** Telemetry functions are stub-like (`FIXME` only), so behavior may diverge from native runtime side effects.
- **Study notes:** `__uncaught_exceptions()` behavior is delegated; correctness hinges on upstream `__processing_throw` contract.

## `sources/gaming/wine/dlls/vcruntime140/new.cpp`
- **Purpose:** Implements global C++ allocation/deallocation operators for scalar/array, throwing/nothrow, and aligned forms.
- **Important symbols/configuration:** Overloads for `operator new/delete` and `new[]/delete[]`; retry loop via `_callnewh(size)`; throws `std::bad_alloc`; uses `malloc/free` and `_aligned_malloc/_aligned_free`; alignment normalized to at least `sizeof(void*)`.
- **Dependencies:** `<new.h>`, `<vcruntime_exception.h>`, `<malloc.h>`; runtime new-handler mechanism (`_callnewh`).
- **Integration role:** Core allocator ABI for C++ code linked against this runtime; ensures expected exception and nothrow semantics.
- **Risks:** Behavioral compatibility is subtle (retry/throw policy, aligned sizing rules, sized-delete forwarding). Deviations can break allocator-sensitive binaries.
- **Study notes:** This file is a high-impact ABI surface; compare signatures and exception guarantees with targeted MSVC version when troubleshooting memory issues.

## `sources/gaming/wine/dlls/vcruntime140/typeinfo.c`
- **Purpose:** Defines/binds `type_info` vtable symbol in Wine PE build.
- **Important symbols/configuration:** `CREATE_TYPE_INFO_VTABLE`; assembly alias exporting mangled symbol `??_7type_info@@6B@` to `type_info_vtable`.
- **Dependencies:** `../msvcrt/cxx.h` macro machinery and `wine/asm.h`; gated by `#ifdef __WINE_PE_BUILD`.
- **Integration role:** Ensures RTTI/type_info binary symbol identity expected by MSVC C++ binaries.
- **Risks:** Mangled-name or vtable-layout mismatch causes RTTI failures across module boundaries.
- **Study notes:** This is ABI glue, not business logic; symbol naming and linkage are the critical parts.

## `sources/gaming/wine/dlls/vcruntime140/typeinfo_root.cpp`
- **Purpose:** Provides a process-global root node for `type_info` cleanup and registers destructor hook in CRT init/term sections.
- **Important symbols/configuration:** `__type_info_root_node` (contains `SLIST_HEADER`), `__wine_destroy_type_info_list()`, external `__std_type_info_destroy_list`, `__ASM_SECTION_POINTER(".section .CRT$XTY", __wine_destroy_type_info_list)`.
- **Dependencies:** Windows SLIST types (`windef.h`, `winnt.h`), assembly-section helper (`wine/asm.h`), MSVC-only path (`#ifdef _MSC_VER`).
- **Integration role:** Hooks runtime teardown to destroy accumulated type_info list state in the expected CRT phase.
- **Risks:** Section-order/constructor-destructor ordering issues can cause leaks or late-shutdown invalid access.
- **Study notes:** `.CRT$XTY` placement is the main mechanism; investigate section ordering when shutdown-time crashes appear.

## `sources/gaming/wine/dlls/vcruntime140/vcruntime140.spec`
- **Purpose:** Export table definition for `vcruntime140.dll`, mixing forwarded exports to `ucrtbase`, local implementations, and unimplemented stubs.
- **Important symbols/configuration:**  
  - Massive forwarding set (EH, RTTI, memory/string, setjmp/longjmp, etc.) to `ucrtbase.*`.  
  - Local exports from this DLL: `__telemetry_main_invoke_trigger`, `__telemetry_main_return_trigger`, `__uncaught_exceptions`, `__vcrt_InitializeCriticalSectionEx`.  
  - Numerous `@ stub` entries (`__BuildCatchObject`, `__report_gsfailure`, `unexpected`, etc.).  
  - Architecture gating (`-arch=i386`, `-arch=!i386`, `-arch=arm`, `-arch=win64`) and relay controls (`-norelay`).
- **Dependencies:** Strong runtime dependency on `ucrtbase` for forwarded implementations; ABI coordination with compiled Wine objects for non-forwarded symbols.
- **Integration role:** Primary ABI contract consumed by Windows binaries; determines what resolves locally vs forwarded vs still stubbed.
- **Risks:** Stubbed EH/runtime symbols can surface as runtime failures in edge cases; wrong arch qualifiers or calling conventions can produce hard crashes.
- **Study notes:** Start compatibility triage here: check whether failing symbol is forwarded, local, or stubbed, then map to corresponding source file or upstream `ucrtbase` behavior.

