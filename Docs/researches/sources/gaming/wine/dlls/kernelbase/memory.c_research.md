# Research: sources/gaming/wine/dlls/kernelbase/memory.c

Source group: `group-018963-f50212ac63d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/kernelbase/loader.c`
- **Purpose:** Implements KernelBase’s module loading/unloading, proc lookup, resource enumeration/access, and activation-context APIs, mostly as Win32-facing wrappers over `ntdll` (`Ldr*`, `Rtl*`, `Nt*` paths).
- **Important symbols/configuration:** `exclusive_datafile` tracking for `LOAD_LIBRARY_AS_DATAFILE_EXCLUSIVE`; `exclusive_datafile_list` + critical section; tagged module handles (`bit0` = datafile, `bit1` = image resource) used by `load_library_as_datafile()` and decoded in `FreeLibrary()`.
- **Key behaviors:** `get_proc_address()` dispatches by name/ordinal; arch-specific `GetProcAddress` wrappers preserve FP/SIMD registers (Delphi delay-load compatibility hack on x64/arm64ec); `load_library()` handles search flags and special datafile/image-resource loading paths; `GetModuleHandleExW()` validates flag combinations carefully.
- **Dependencies:** Heavy reliance on `LdrLoadDll`, `LdrGetDllHandleEx`, `LdrGetProcedureAddress`, `LdrFindResource*`, `RtlImageNtHeader`, `ApiSetQueryApiSetPresenceEx`, activation-context `Rtl*` APIs, plus Wine list/exception/debug helpers.
- **Integration role:** Core boundary where Win32 loader/resource APIs are normalized into NT status flows (`set_ntstatus` + `RtlNtStatusToDosError`) and compatibility quirks are enforced.
- **Risks/limitations:** Multiple semi-stubs (`LoadPackagedLibrary`, minimal `LoadAppInitDlls`); resource enum flags like `RESOURCE_ENUM_MUI_SYSTEM`/`VALIDATE` are acknowledged but not implemented; tagged-handle scheme is nontrivial and easy to misuse; delayed file-handle close path depends on correct list bookkeeping; callback-based resource enumeration guards page faults but still executes untrusted callbacks.
- **Study notes:** Good file for understanding Wine’s “Win32 façade over ntdll” pattern and how compatibility fixes are done at ABI-call boundary level.

### `sources/gaming/wine/dlls/kernelbase/main.c`
- **Purpose:** KernelBase process attach/init entry plus miscellaneous API surface: math helper (`MulDiv`), AppPolicy stubs, perf-counter provider APIs, COM utility (`QISearch`), and accept-language helpers.
- **Important symbols/configuration:** Global `is_wow64` is set in `DllMain`; `DllMain` calls `init_global_data()`, `init_locale()`, `init_startup_info()`, `init_console()`; perf model uses `perf_provider`, `counterset_template`, `counterset_instance` with `HANDLE` as direct provider pointer.
- **Key behaviors:** `MulDiv` performs signed rounding with divisor normalization; AppPolicy functions mostly return permissive desktop defaults; perf APIs allocate/register counter sets and instances and allow direct/ref value updates; `QISearch` does table-driven `QueryInterface`; `GetAcceptLanguagesW/A` prefer IE registry value then fallback to locale-derived RFC1766-ish tag.
- **Dependencies:** Registry APIs, COM `IUnknown_AddRef`, perflib structures, Wine list/debug helpers, locale APIs (`GetLocaleInfoW`, `LCMapStringW`), and shared initialization routines from other kernelbase units.
- **Integration role:** Mixes bootstrapping and compatibility shims that other modules rely on (notably `is_wow64` consumers and global-data init).
- **Risks/limitations:** Many `FIXME`/semi-stub functions may over-report support; perf provider code appears unsynchronized (no internal locking); handle-as-pointer model is fragile if callers misuse handles; AppPolicy/Quirk stubs can hide behavior differences; language-registry path does limited error handling.
- **Study notes:** This file is a “glue layer” rather than one subsystem; focus on which exports are fidelity-critical vs intentionally stubbed.

### `sources/gaming/wine/dlls/kernelbase/memory.c`
- **Purpose:** Broad implementation of memory/VM APIs, heap/global-local memory compatibility, NUMA/system-info queries, CPU context/XState helpers, and firmware table access.
- **Important symbols/configuration:** `memstatus_section` + 1s cached `GlobalMemoryStatusEx`; page alignment macros `ROUND_ADDR`/`ROUND_SIZE`; ARM64-only cross-process worklist notification helpers; legacy movable-memory handle table (`global_data.mem_entries`, `MAX_MEM_HANDLES`, `next_free_mem`).
- **Key behaviors:** Most Win32 VM APIs map directly to `Nt*` primitives with status translation; `WriteProcessMemory()` is the most complex path (temporarily relaxes execute-only/read-exec protections, writes, flushes instruction cache, emits cross-process notifications); `LocalAlloc/LocalReAlloc/LocalLock` emulate historical moveable/discardable semantics atop process heap + metadata table.
- **Dependencies:** Extensive `NtQuerySystemInformation`, `NtAllocateVirtualMemory(Ex)`, `NtMapViewOfSection(Ex)`, `NtProtectVirtualMemory`, `Rtl*Heap`/extended-context APIs, plus Wine exception/debug channels.
- **Integration role:** Central memory compatibility layer ensuring Windows-like semantics (including legacy/Win9x branches and app-container-style `FromApp` restrictions) while delegating real VM operations to ntdll/syscalls.
- **Risks/limitations:** Numerous stubs (`AllocateUserPhysicalPages`, NUMA detail APIs, file cache sizing APIs); some NUMA APIs ignore preferred node; handle-table capacity is fixed; correctness depends on subtle handle tagging/validation; cached memory status trades freshness for stability; several behaviors are approximations (`ullAvailVirtual` from working set).
- **Study notes:** This is a high-value file for understanding Wine’s compatibility philosophy: syscall wrappers for normal paths, plus targeted semantic emulation where Windows behavior diverges from straightforward NT calls.

