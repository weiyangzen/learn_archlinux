# Research: sources/virtualization-containers/qemu/qga/vss-win32/requester.cpp

Source group: `group-036571-6ed8114e3d90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/qga/vss-win32/install.cpp`
- **Purpose**: Implements Windows-side install/uninstall flows for the QGA VSS provider as a COM DLL + COM+ application + VSS provider registration, plus service stop helper.
- **Important symbols/config**:
  - Error helpers: `errmsg`, `errmsg_dialog`, `chk`/`_chk` macros.
  - COM catalog workflow: `QGAProviderFind`, `QGAProviderCount`, `QGAProviderRemove`.
  - Registration APIs: `COMRegister`, `COMUnregister`, `DllRegisterServer`, `DllUnregisterServer`, exported wrappers `DLLCOMRegister`/`DLLCOMUnregister`.
  - SID/user resolution: `GetAdminName`, `getNameByStringSID`.
  - Registry writer: `CreateRegistryKey`.
- **Dependencies**:
  - COM+/Catalog (`ICOMAdminCatalog2`, `ICatalogCollection`, `ICatalogObject`), WMI (`IWbem*`), VSS admin (`IVssAdmin`), Win32 registry/service APIs.
  - Shared globals/constants from `vss-common.h`/`vss-handles.h` and `g_hinstDll` from `provider.cpp`.
- **Integration role**:
  - Bridges DLL registration with system VSS registration and COM+ service setup.
  - Creates role assignments (Administrators + SYSTEM) for COM+ app.
  - Used by exported entrypoints listed in `.def` for installer invocation.
- **Risks**:
  - Wide/narrow string mixing (`strlen`, `sprintf`, fixed buffers) can be brittle.
  - `OpenService(..., SC_MANAGER_ALL_ACCESS)` appears over-privileged/possibly wrong desired access constant.
  - Error paths are complex; partial registration rollback relies on `COMUnregister`/`DllUnregisterServer`.
- **Study notes**:
  - Read with `qga-vss.def` to understand externally callable installer surface.
  - Follow call chain: `DLLCOMRegister -> COMRegister -> DllRegisterServer + COM+ catalog changes`.

## `sources/virtualization-containers/qemu/qga/vss-win32/install.h`
- **Purpose**: Minimal installer header exposing `StopService`.
- **Important symbols**: `STDAPI StopService(void);`
- **Dependencies**: Includes `<comadmin.h>` for COM types/macros.
- **Integration role**: Consumed by requester to stop provider service after thaw cleanup.
- **Risks**: Tiny API surface; no explicit namespace/versioning.
- **Study notes**: Pair with `install.cpp` `StopService` implementation and thaw flow in `requester.cpp`.

## `sources/virtualization-containers/qemu/qga/vss-win32/meson.build`
- **Purpose**: Build definition for `qga-vss` shared module and type library generation.
- **Important symbols/config**:
  - `shared_module('qga-vss', [...])` with sources: requester/provider/install/debug + generated header.
  - Link hardening/Windows interop args (`-fstack-protector-*`, stdcall alias/fixup).
  - `vs_module_defs: 'qga-vss.def'` controls exports.
  - TLB generation from `qga-vss.idl` using `midl` or fallback `widl`.
- **Dependencies**: `ole32`, `oleaut32`, `shlwapi`, `uuid`, `socket`.
- **Integration role**: Produces DLL and `.tlb` artifact required by COM+ installation path in `install.cpp`.
- **Risks**:
  - Toolchain differences (`midl` vs `widl`) can produce compatibility quirks.
  - Stdcall fixup flags may mask calling-convention mismatches.
- **Study notes**: Validate that output `qga-vss.tlb` lands where installer expects (`dllPath` with `.tlb` suffix).

## `sources/virtualization-containers/qemu/qga/vss-win32/provider.cpp`
- **Purpose**: Implements COM class factory and core VSS provider COM interfaces used during freeze/thaw orchestration.
- **Important symbols/config**:
  - COM lifecycle globals: `g_nComObjsInUse`, `g_hinstDll`, `LockModule`, `DllCanUnloadNow`, `DllMain`.
  - Provider classes: `CQGAVssProvider`, `CQGAVSSEnumObject`, `CQGAVssProviderFactory`.
  - Key behavior: `IsVolumeSupported` checks `EVENT_NAME_FROZEN`; `CommitSnapshots` signals `EVENT_NAME_FROZEN`, waits for `EVENT_NAME_THAW`, signals timeout via `EVENT_NAME_TIMEOUT`.
  - GUID/IID constants for VSS/COM interfaces.
- **Dependencies**:
  - VSS provider interfaces (`vsprov.h`) and shared event names from `vss-handles.h`.
  - Win32 event APIs for IPC with requester.
- **Integration role**:
  - Provider side of the synchronization contract with requester (`requester_freeze`/`requester_thaw`).
  - Exposes COM class object used by VSS coordinator after registration.
- **Risks**:
  - Many interface methods are stubs returning `S_OK`/`E_NOTIMPL`; correctness depends on minimal path used by QGA.
  - `CommitSnapshots` failure paths return generic `E_FAIL`, reducing diagnosability.
- **Study notes**:
  - Core handshake is event-driven, not data-rich snapshot management.
  - Compare with requester polling loop to understand timing behavior.

## `sources/virtualization-containers/qemu/qga/vss-win32/qga-vss.def`
- **Purpose**: Defines DLL export table and visibility.
- **Important symbols/config**:
  - Public installer exports: `DLLCOMRegister`, `DLLCOMUnregister`.
  - Private exports include COM/VSS entrypoints and requester functions.
- **Dependencies**: Must align with function names implemented in C++ sources and linker settings.
- **Integration role**: Controls what external tooling/callers can invoke from built DLL.
- **Risks**:
  - Name/export mismatch breaks registration tooling.
  - Private exports still technically exported; caller misuse possible if discovered.
- **Study notes**: Cross-check with Meson `vs_module_defs` and function signatures for calling convention compatibility.

## `sources/virtualization-containers/qemu/qga/vss-win32/qga-vss.idl`
- **Purpose**: COM type library declaration for `QGAVSSHWProvider`.
- **Important symbols/config**:
  - Library UUID: `103B8142-...`
  - Coclass UUID: `6E6A3492-...` (matches `CLSID_QGAVSSProvider`/`g_szClsid`).
  - Default interface is `IUnknown`.
- **Dependencies**: Imports `oaidl.idl`, `ocidl.idl`, `stdole2.tlb`.
- **Integration role**: Generates `.tlb` consumed during COM+ `InstallComponent`.
- **Risks**:
  - Minimal interface typing; limited metadata for tooling/introspection.
- **Study notes**: UUID consistency across IDL, registry constants, and provider code is critical.

## `sources/virtualization-containers/qemu/qga/vss-win32/requester.cpp`
- **Purpose**: Implements VSS requester logic invoked by qemu-ga to freeze/thaw filesystems via VSS.
- **Important symbols/config**:
  - Dynamic VSSAPI binding: `requester_init`, `requester_deinit`, function pointers for `CreateVssBackupComponents` and `VssFreeSnapshotProperties`.
  - State container: `vss_ctx` (VSS interfaces, events, frozen volume count).
  - Main ops: `requester_freeze`, `requester_thaw`.
  - Timing constants: `VSS_TIMEOUT_FREEZE_MSEC`, `VSS_TIMEOUT_EVENT_MSEC`.
  - Registry-driven backup mode: `get_vss_backup_type()` from `QGA_PROVIDER_REGISTRY_ADDRESS\VssOption`.
- **Dependencies**:
  - VSS requester/writer APIs (`vsbackup.h`, `vswriter.h`), event names from `vss-handles.h`, error callback contract from `requester.h`.
  - `StopService()` from installer module.
- **Integration role**:
  - Initiates snapshot set, coordinates with provider through global named events, reports errors back into qemu-ga error framework.
  - Supports all fixed volumes or user-provided mountpoint list.
- **Risks**:
  - Global mutable context (`vss_ctx`) implies non-reentrant/thread-sensitive behavior.
  - Manual memory/conversion path for mountpoints (`new wchar_t[]`, `mbstowcs_s`) can fail silently if input is malformed.
  - Complex async/error flow with several early exits; thaw correctness depends on event/state consistency.
- **Study notes**:
  - Freeze/thaw contract hinges on `DoSnapshotSet` progress polling and provider’s `CommitSnapshots`.
  - Backup-type registry override is a key runtime tuning point.

## `sources/virtualization-containers/qemu/qga/vss-win32/requester.h`
- **Purpose**: C-compatible API and data contracts for requester module.
- **Important symbols/config**:
  - `ErrorSetFunc`/`ErrorSet` callback indirection to avoid linking glib inside DLL.
  - `volList` linked-list type for mountpoints.
  - Public API: `requester_init`, `requester_deinit`, `requester_freeze`, `requester_thaw`.
- **Dependencies**: `STDAPI` from `basetyps.h`; expects `G_GNUC_PRINTF` availability from broader build environment.
- **Integration role**: Interface boundary between qemu-ga core and VSS requester implementation.
- **Risks**:
  - Noted restriction: `ErrorSet.errp` must not be null.
  - Typo in `requester_thaw` arg name (`mountpints`) is harmless but indicates interface roughness.
- **Study notes**: Validate caller always initializes `ErrorSet` correctly before invoking freeze/thaw.

## `sources/virtualization-containers/qemu/qga/vss-win32/vss-common.h`
- **Purpose**: Shared constants/utilities and compatibility shims for VSS/COM code.
- **Important symbols/config**:
  - Provider IDs/CLSID/ProgID constants (`g_gProviderId`, `g_gProviderVersion`, `CLSID_QGAVSSProvider`, `g_szClsid`, `g_szProgid`).
  - Windows/VSS compatibility macro hacks before including `<vss.h>`.
  - RAII helpers: `COMPointer<T>`, `COMInitializer`.
  - `L(a)` macro for wide-string conversion.
- **Dependencies**: Windows headers, `shlwapi.h`, `vss.h`, `vss-handles.h`.
- **Integration role**: Central shared header used by installer/provider/requester/debug modules.
- **Risks**:
  - Aggressive macro redefinitions (`_declspec`, `uuid`, RPC annotations) can conflict with other includes.
  - Global `const` definitions in header rely on C++ linkage behavior; inclusion discipline matters.
- **Study notes**: This file explains many portability decisions for mingw/SDK mismatch environments.

## `sources/virtualization-containers/qemu/qga/vss-win32/vss-debug.cpp`
- **Purpose**: Implements debug logging utility for VSS module.
- **Important symbols/config**: `qga_debug_internal(func, fmt, ...)` with fixed buffers, thread ID prefix, `OutputDebugString` + `stderr`.
- **Dependencies**: Win32 thread/debug APIs, `vss-debug.h`, `vss-common.h` (`QGA_PROVIDER_NAME`).
- **Integration role**: Unified tracing backend for macros used across all source files.
- **Risks**:
  - Truncation possible due to fixed-size buffers.
  - Logs may leak operational details in production if not filtered.
- **Study notes**: Useful anchor for reconstructing control flow from runtime traces.

## `sources/virtualization-containers/qemu/qga/vss-win32/vss-debug.h`
- **Purpose**: Declares debug function and convenience macros.
- **Important symbols/config**:
  - `qga_debug_internal(...)`
  - Macros: `qga_debug`, `qga_debug_begin`, `qga_debug_end`.
- **Dependencies**: Includes `vss-handles.h` (for provider name macro), `G_GNUC_PRINTF` macro availability.
- **Integration role**: Lightweight instrumentation layer used throughout install/provider/requester.
- **Risks**: Macro-based logging can evaluate arguments even when logging might be undesired.
- **Study notes**: `begin/end` macros are heavily used to bracket function execution paths.

## `sources/virtualization-containers/qemu/qga/vss-win32/vss-handles.h`
- **Purpose**: Defines shared naming constants for provider identity, registry path, and named events.
- **Important symbols/config**:
  - `QGA_PROVIDER_NAME`, `QGA_PROVIDER_LNAME`, `QGA_PROVIDER_VERSION`.
  - `QGA_PROVIDER_REGISTRY_ADDRESS` (location for requester option lookup).
  - Global event names: `EVENT_NAME_FROZEN`, `EVENT_NAME_THAW`, `EVENT_NAME_TIMEOUT`.
- **Dependencies**: Uses `L()` macro and `QEMU_VERSION` (provided by wider build context).
- **Integration role**: Naming contract between requester/provider/installer and Windows system objects.
- **Risks**:
  - Event names are global namespace objects; collision/spoofing risks if ACLs are broad.
  - Changing names breaks freeze/thaw handshake.
- **Study notes**: Start here when tracing cross-module coupling; these constants define most runtime rendezvous points.

