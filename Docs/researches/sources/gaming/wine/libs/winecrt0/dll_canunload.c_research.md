# Research: sources/gaming/wine/libs/winecrt0/dll_canunload.c

Source group: `group-020273-13349357a09f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/winecrt0/Makefile.in`
- **Purpose:** Defines `libwinecrt0.a`, a static startup/runtime support library for Wine PE/so entry glue.
- **Important symbols/config:** `STATICLIB = libwinecrt0.a`; `SOURCES` enumerates CRT entrypoints, exception/setjmp glue, debug fallbacks, TLS, delay-load, registration, and Unix bridge code.
- **Dependencies:** Build-system consumes Wine make rules; object selection is compile-time gated inside each source (`__WINE_PE_BUILD`, arch macros).
- **Integration role:** Central “default runtime scaffolding” linked into Wine-built DLL/EXE modules.
- **Risks/study notes:** Behavior changes in any listed source affect many modules transitively; track macro-gated codepaths per target architecture/format.

## `sources/gaming/wine/libs/winecrt0/arm64ec.c`
- **Purpose:** Arm64EC runtime glue and metadata export surface.
- **Important symbols/config:** Exposes many `__os_arm64x_*` and CFG pointers as zero-initialized slots; defines `__os_arm64x_dispatch_icall/check_*` data symbols; `__icall_helper_arm64ec` thunk; `__chpe_metadata` block in `.rdata`.
- **Dependencies:** `wine/asm.h`, Windows headers, Arm64EC ABI (`__arm64ec__` only).
- **Integration role:** Supplies loader/dispatcher metadata and indirect-call hooks needed for hybrid x64/arm64ec execution.
- **Risks/study notes:** Extremely ABI/layout sensitive (metadata ordering, section placement, unwind/seh directives). Small field/order mistakes can break loader interop.

## `sources/gaming/wine/libs/winecrt0/crt_dllmain.c`
- **Purpose:** Default `DllMainCRTStartup` for PE builds.
- **Important symbols/config:** Uses `__xi_*` (C init with error), `__xc_*` (C++ ctors), `__xt_*` (termination); `fallback_initterm[_e]`.
- **Dependencies:** User-provided `DllMain`; CRT section tables.
- **Integration role:** Runs language runtime init before `DllMain`, and termination callbacks on process detach.
- **Risks/study notes:** Init failure short-circuits attach; detach always runs fallback termination after `DllMain`.

## `sources/gaming/wine/libs/winecrt0/crt_fltused.c`
- **Purpose:** Satisfies MSVC `_fltused` reference.
- **Important symbols/config:** `int _fltused = 0;` under `__WINE_PE_BUILD`.
- **Dependencies:** Linker symbol convention only.
- **Integration role:** Prevents unresolved symbol when float support pulls CRT expectations.
- **Risks/study notes:** Minimal; value is placeholder, not functional FP runtime logic.

## `sources/gaming/wine/libs/winecrt0/debug.c`
- **Purpose:** Fallback Wine debug channel/output implementation when native helpers are unavailable.
- **Important symbols/config:** Lazy-loaded function pointers (`p__wine_dbg_*`) from `ntdll`; fallback parsers for `WINEDEBUG`; channel option table; default classes `fixme/err/warn/trace`.
- **Dependencies:** `wine/debug.h`, Win32 heap/env APIs, `GetProcAddress` on `ntdll`.
- **Integration role:** Preserves Wine debug macros behavior in PE context even without full runtime linkage.
- **Risks/study notes:** Explicitly “not 100% thread-safe”; lock-free shared state (`debug_options`, partial line tracking) may race under heavy multi-thread logging.

## `sources/gaming/wine/libs/winecrt0/delay_load.c`
- **Purpose:** Implements delayed-import resolver entrypoint.
- **Important symbols/config:** `__delayLoadHelper2()` calls `ResolveDelayLoadedAPI(...)` with `DelayLoadFailureHook`; `image_base()` differs for PE vs non-PE.
- **Dependencies:** `delayloadhandler.h`, loader APIs/types (`IMAGE_DELAYLOAD_DESCRIPTOR`, thunks).
- **Integration role:** Enables `/DELAYLOAD`-style import fixups at first call.
- **Risks/study notes:** Correct module base computation is critical; non-PE path relies on Wine NT header conventions.

## `sources/gaming/wine/libs/winecrt0/dll_canunload.c`
- **Purpose:** Default COM-style unload probe.
- **Important symbols/config:** `DllCanUnloadNow()` returns `S_FALSE`.
- **Dependencies:** COM/Win32 types.
- **Integration role:** Safe default prevents accidental unload for modules that do not track lock counts.
- **Risks/study notes:** Conservative behavior; can leak residency unless module overrides with real refcount logic.

## `sources/gaming/wine/libs/winecrt0/dll_entry.c`
- **Purpose:** Default entrypoint wrapper for `.dll.so` modules.
- **Important symbols/config:** `__wine_spec_dll_entry()` calls `__wine_init_so_dll()` on `DLL_PROCESS_ATTACH`, then forwards to `DllMain`.
- **Dependencies:** `DllMain`, so-init helper.
- **Integration role:** Bridges Unix `.so` initializer path into Windows-style DLL lifecycle.
- **Risks/study notes:** Initialization ordering matters; failures in so-init are not explicitly surfaced here.

## `sources/gaming/wine/libs/winecrt0/dll_main.c`
- **Purpose:** Default `DllMain` implementation.
- **Important symbols/config:** Disables thread attach/detach callbacks on process attach via `DisableThreadLibraryCalls`.
- **Dependencies:** Winbase.
- **Integration role:** Lightweight fallback for modules without custom `DllMain`.
- **Risks/study notes:** Skipping thread notifications may be incompatible with modules expecting per-thread init.

## `sources/gaming/wine/libs/winecrt0/dll_register.c`
- **Purpose:** Default `DllRegisterServer` / `DllUnregisterServer`.
- **Important symbols/config:** Thin wrappers around `__wine_register_resources()` and `__wine_unregister_resources()`.
- **Dependencies:** Resource-registration support in `register.c`.
- **Integration role:** Gives COM registration entrypoints automatically for resource-driven modules.
- **Risks/study notes:** Success depends on resource payload format and ATL registrar availability.

## `sources/gaming/wine/libs/winecrt0/dll_soinit.c`
- **Purpose:** Executes ELF init hooks for `.so` modules in Wine context.
- **Important symbols/config:** `__wine_init_so_dll()` discovers `link_map`, scans dynamic tags (`0x60009994/95/96`) for init array/function, invokes them.
- **Dependencies:** `dladdr1`/`dlinfo`, ELF/link headers, platform libc loader structures.
- **Integration role:** Ensures Unix-side constructors run when module is entered through Wine DLL path.
- **Risks/study notes:** Loader-structure assumptions are platform/version sensitive; FreeBSD has special relocbase workaround logic.

## `sources/gaming/wine/libs/winecrt0/dll_version.c`
- **Purpose:** Default `DllGetVersion` implementation from module version resource.
- **Important symbols/config:** Parses `VS_VERSION_INFO` resource, validates `VS_FFI_SIGNATURE`, fills `DLLVERSIONINFO` or `DLLVERSIONINFO2`.
- **Dependencies:** Resource APIs (`FindResourceW`, `LoadResource`), `shlwapi.h` version structs.
- **Integration role:** Provides shell/version-query compatibility without module-specific code.
- **Risks/study notes:** Strictly returns `E_INVALIDARG` on missing/malformed resources or unexpected `cbSize`.

## `sources/gaming/wine/libs/winecrt0/exception.c`
- **Purpose:** Wine SEH filter/finally/unwind support.
- **Important symbols/config:** Arch-specific `__wine_rtl_unwind` implementations; handlers `__wine_exception_handler*`, `__wine_finally_handler*`; `unwind_target` longjmp path.
- **Dependencies:** `wine/exception.h`, `RtlUnwind`, Wine frame layout (`__WINE_FRAME`).
- **Integration role:** Implements `__TRY/__EXCEPT/__FINALLY`-style runtime behavior in Wine-compiled code.
- **Risks/study notes:** Control-flow correctness is architecture-specific and fragile; wrong unwind semantics can corrupt stack/exception state.

## `sources/gaming/wine/libs/winecrt0/exe16_entry.c`
- **Purpose:** Default entry for 16-bit executables (i386 only).
- **Important symbols/config:** `__wine_spec_exe16_entry()` initializes task, extracts PSP command tail, calls `WinMain16`, exits thread.
- **Dependencies:** WOW16 APIs (`InitTask16`, `MapSL`, `WOWGlobalLock16`), `PDB16`.
- **Integration role:** Compatibility bridge for legacy 16-bit program startup.
- **Risks/study notes:** Legacy segment/selector assumptions; manual cmdline copy/allocation path.

## `sources/gaming/wine/libs/winecrt0/exe_entry.c`
- **Purpose:** Default narrow-char EXE entrypoint.
- **Important symbols/config:** `build_argv()` implements Windows quoting/backslash parsing; `__wine_spec_exe_entry()` calls `__wine_init_so_dll()` then `main(argc, argv)` and `ExitProcess`.
- **Dependencies:** `GetCommandLineA`, heap APIs, user `main`.
- **Integration role:** Converts process command line to argv and boots C `main` in Wine `.exe.so` context.
- **Risks/study notes:** Command-line parsing must match Windows edge cases; no explicit allocation failure handling.

## `sources/gaming/wine/libs/winecrt0/exe_main.c`
- **Purpose:** Default `main` shim that forwards to `WinMain`.
- **Important symbols/config:** Strips executable token from command line with quote/backslash logic; sets default `SW_SHOWNORMAL` if startup flag absent.
- **Dependencies:** `GetCommandLineA`, `GetStartupInfoA`, `WinMain`.
- **Integration role:** Lets GUI-style programs provide `WinMain` while still linking through `main`.
- **Risks/study notes:** Parsing duplication vs other entry code can drift; assumes ANSI command line path.

## `sources/gaming/wine/libs/winecrt0/exe_wentry.c`
- **Purpose:** Default Unicode EXE entrypoint.
- **Important symbols/config:** Wide `build_argv()` analog; `__wine_spec_exe_wentry()` calls `wmain`.
- **Dependencies:** `GetCommandLineW`, heap APIs, user `wmain`, so-init hook.
- **Integration role:** Unicode argv startup path for Wine `.exe.so` binaries.
- **Risks/study notes:** Same parser consistency/allocation concerns as narrow version.

## `sources/gaming/wine/libs/winecrt0/exe_wmain.c`
- **Purpose:** Default `wmain` shim forwarding to `wWinMain`.
- **Important symbols/config:** Wide command-line stripping logic; startup `wShowWindow` defaulting.
- **Dependencies:** `GetCommandLineW`, `GetStartupInfoW`, `wWinMain`.
- **Integration role:** Bridges console-style Unicode startup to GUI Unicode entrypoint.
- **Risks/study notes:** Must stay behavior-aligned with ANSI counterpart for parity.

## `sources/gaming/wine/libs/winecrt0/gcc_ctors.c`
- **Purpose:** GCC constructor/destructor integration for PE builds.
- **Important symbols/config:** Reads `__CTOR_LIST__` / `__DTOR_LIST__`; installs callbacks via `.CRT$XCB` (ctors) and `.CRT$XTB` (dtors).
- **Dependencies:** GCC crt list conventions, section-order semantics.
- **Integration role:** Ensures GCC-style static init/fini runs in Wine PE modules.
- **Risks/study notes:** Reliant on exact list encoding (`-1` sentinel handling) and section ordering.

## `sources/gaming/wine/libs/winecrt0/register.c`
- **Purpose:** Resource-driven COM/ATL registration helpers.
- **Important symbols/config:** `__wine_register_resources()` / `__wine_unregister_resources()` enumerate `WINE_REGISTRY` resources; UTF-8 to UTF-16 conversion; registrar replacements (`MODULE`, `SystemRoot`).
- **Dependencies:** ATL (`atl100.dll`, `AtlCreateRegistrar`), `IRegistrar`, resource APIs.
- **Integration role:** Backend used by default `DllRegisterServer` wrappers.
- **Risks/study notes:** Hard dependency on `atl100.dll`; malformed resource scripts or conversion failures return COM errors.

## `sources/gaming/wine/libs/winecrt0/setjmp.c`
- **Purpose:** Architecture-specific `__wine_setjmpex` / `__wine_longjmp` for Wine exception model.
- **Important symbols/config:** Per-arch assembly saves/restores callee-saved regs + FP/SIMD state; arm64ec path calls `__os_arm64x_get_x64_information` / `set_x64_information`.
- **Dependencies:** `wine/exception.h` buffer layout, compiler/ABI conventions.
- **Integration role:** Core non-local jump mechanism used by Wine SEH/unwind helpers.
- **Risks/study notes:** Highly sensitive to struct offsets and ABI changes; state corruption risk if layouts diverge.

## `sources/gaming/wine/libs/winecrt0/stub.c`
- **Purpose:** Common behavior for unimplemented exports.
- **Important symbols/config:** `__wine_spec_unimplemented_stub(module,function)` raises `EXCEPTION_WINE_STUB` as non-continuable in an infinite loop.
- **Dependencies:** `RaiseException`, Wine exception code definitions.
- **Integration role:** Provides consistent failure mode and diagnostic payload for stubbed APIs.
- **Risks/study notes:** Intentional hard failure; if unhandled, process will terminate repeatedly at callsite.

## `sources/gaming/wine/libs/winecrt0/tls.c`
- **Purpose:** Declares PE TLS structures/anchors.
- **Important symbols/config:** `_tls_index`, `.tls` start/end markers, `.CRT$XLA`/`XLZ` callback bounds, `_tls_used` directory struct; i386 exports `_tls_array` absolute symbol at TEB offset.
- **Dependencies:** PE loader TLS conventions, section naming/linker behavior.
- **Integration role:** Enables thread-local storage initialization and callback dispatch for Wine PE modules.
- **Risks/study notes:** Section placement and pointer fields must be exact; i386 fixed-offset trick is ABI-coupled.

## `sources/gaming/wine/libs/winecrt0/unix_lib.c`
- **Purpose:** Bridge for calling/loading Unix-side portions of builtin DLLs.
- **Important symbols/config:** Lazy dispatcher init (`__wine_unix_call_dispatcher`), ntdll export lookup (`__wine_unix_call_dispatcher*`), fallback `STATUS_DLL_NOT_FOUND`; APIs `__wine_init_unix_call`, `__wine_load_unix_lib`, `__wine_unload_unix_lib`.
- **Dependencies:** NTDLL internals (`LdrGetDllHandle`, `RtlFindExportedRoutineByName`, `NtQueryVirtualMemory` with Wine-specific `MemoryWine*` classes), `wine/unixlib.h`.
- **Integration role:** Runtime handshake between PE side and Unix implementation modules.
- **Risks/study notes:** Depends on Wine-private memory information classes and exported dispatcher names; arm64ec has separate trampoline path that must stay in sync.

