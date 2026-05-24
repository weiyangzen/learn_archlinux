# Research: sources/gaming/wine/dlls/wuapi/wuapi_private.h

Source group: `group-019853-eed3f9b12723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wuapi/Makefile.in`
- Purpose: Build recipe for Wine’s `wuapi.dll` (Windows Update API COM server stub implementation).
- Important symbols/configuration: `MODULE = wuapi.dll`; `IMPORTS = uuid ole32 advapi32`; `EXTRADLLFLAGS = -Wb,--prefer-native`; `SOURCES` lists all implementation units plus typelib IDL.
- Dependencies: Wine build system, COM/runtime libs (`ole32`, `uuid`), registry/security helpers (`advapi32`), IDL toolchain for `wuapi_tlb.idl`.
- Integration role: Defines link/load behavior and compilation unit membership; `--prefer-native` biases to native DLL when available.
- Risks: Native-preference can mask builtin behavior during testing; missing source registration here would silently drop COM classes/features.
- Study notes: Start here to map component surface area quickly before diving into per-interface stubs.

### `sources/gaming/wine/dlls/wuapi/downloader.c`
- Purpose: Implements COM object for `IUpdateDownloader`.
- Important symbols/configuration: `update_downloader` struct (`IUpdateDownloader_iface`, `refs`), vtable `update_downloader_vtbl`, factory `UpdateDownloader_create`.
- Dependencies: `wuapi.h` interface definitions, Wine COM patterns (`COBJMACROS`, `QueryInterface/AddRef/Release`), `HeapAlloc/HeapFree`, `Interlocked*`.
- Integration role: Created via `IUpdateSession::CreateUpdateDownloader`; provides downloader object identity and method table.
- Risks: Almost all operational methods return `E_NOTIMPL`; only `put_IsForced` returns `S_OK` without state persistence, which can mislead callers.
- Study notes: This is a lifecycle-correct skeleton; functional behavior still missing (state fields, async job objects, download result plumbing).

### `sources/gaming/wine/dlls/wuapi/installer.c`
- Purpose: Implements COM object for `IUpdateInstaller`.
- Important symbols/configuration: `update_installer` object, `update_installer_vtbl`, `UpdateInstaller_create`; `get_IsBusy` is a semi-stub returning `VARIANT_FALSE`.
- Dependencies: Same Wine COM/runtime primitives as other units; `wuapi_private.h` for internal factory exposure.
- Integration role: Instantiated by session and directly via class factory (`CLSID_UpdateInstaller` in `main.c`).
- Risks: Install/uninstall flows (`BeginInstall`, `Install`, `RunWizard`, etc.) are `E_NOTIMPL`; fake non-busy status may hide unsupported behavior in clients.
- Study notes: Good place to add minimally correct state machine first (`IsBusy`, queued jobs) before full install semantics.

### `sources/gaming/wine/dlls/wuapi/main.c`
- Purpose: DLL COM entrypoint/class factory dispatch (`DllGetClassObject`) for wuapi classes.
- Important symbols/configuration: `wucf` class-factory wrapper with function pointer `pfnCreateInstance`; static factories `sessioncf`, `updatescf`, `sysinfocf`, `installercf`.
- Dependencies: COM base interfaces (`IClassFactory`), CLSID/IID from `wuapi.h`, internal constructors from `wuapi_private.h`.
- Integration role: Central object activation router mapping CLSIDs to constructors, then `QueryInterface` for requested interface.
- Risks: Only 4 CLSIDs exposed here; if additional classes are needed, registration/dispatch gaps cause `CLASS_E_CLASSNOTAVAILABLE`. `AddRef/Release` are constant no-op style (common for static factories, but nonstandard-looking).
- Study notes: This file defines externally creatable object set; compare with native wuapi CLSID matrix when assessing compatibility gaps.

### `sources/gaming/wine/dlls/wuapi/searcher.c`
- Purpose: Implements COM object for `IUpdateSearcher`.
- Important symbols/configuration: `update_searcher` struct/vtable/factory; methods for server selection, history, synchronous/asynchronous search API.
- Dependencies: `wuapi.h` interfaces and enums (`ServerSelection`, `ISearchResult`, etc.), Wine COM memory/refcount patterns.
- Integration role: Returned by `IUpdateSession::CreateUpdateSearcher`; expected entrypoint for update discovery/filtering.
- Risks: Search pipeline methods (`Search`, `BeginSearch`, `EndSearch`) all `E_NOTIMPL`; some setters return `S_OK` without persisted state (`put_CanAutomaticallyUpgradeService`).
- Study notes: Prioritize implementing `Search(criteria)` plus minimal result collection to unlock many client code paths.

### `sources/gaming/wine/dlls/wuapi/session.c`
- Purpose: Implements `IUpdateSession`, the hub object for creating searcher/downloader/installer.
- Important symbols/configuration: `update_session` struct/vtable; functional creators `CreateUpdateSearcher`, `CreateUpdateDownloader`, `CreateUpdateInstaller`.
- Dependencies: Internal constructors from `wuapi_private.h`; COM core functions and Windows heap/interlocked APIs.
- Integration role: Main orchestration object; even with stubbed subcomponents, this enables object graph creation used by automation clients.
- Risks: Session properties (`ClientApplicationID`, `ReadOnly`, `WebProxy`) mostly unimplemented; may break scripts that inspect/configure session metadata before operations.
- Study notes: This is the best integration choke point for shared config propagation once member objects start storing real state.

### `sources/gaming/wine/dlls/wuapi/systeminfo.c`
- Purpose: Implements `ISystemInformation`.
- Important symbols/configuration: `systeminfo` object/vtable/factory; `get_RebootRequired` returns `VARIANT_FALSE` with `S_OK`.
- Dependencies: Standard Wine COM scaffolding; `wuapi_private.h` factory export.
- Integration role: Exposed via `CLSID_SystemInformation` in `main.c`; provides system-level update status queries.
- Risks: `get_OemHardwareSupportLink` and automation IDispatch methods are `E_NOTIMPL`; hardcoded reboot status may be incorrect for real environments.
- Study notes: This is a small surface with one concrete behavior; low effort target for incremental fidelity improvements.

### `sources/gaming/wine/dlls/wuapi/updates.c`
- Purpose: Implements `IAutomaticUpdates`.
- Important symbols/configuration: `automatic_updates` object/vtable/factory; `Pause` and `Resume` return `S_OK`, most others are stubs.
- Dependencies: COM boilerplate + `wuapi` interface contracts.
- Integration role: Exposed via `CLSID_AutomaticUpdates`; models system auto-update control surface.
- Risks: Mixed stub semantics (`S_OK` for no-op pause/resume vs `E_NOTIMPL` elsewhere) can produce false positives in app logic.
- Study notes: Decide a consistent stub policy (fail-fast vs no-op) before extending to avoid compatibility regressions.

### `sources/gaming/wine/dlls/wuapi/wuapi.spec`
- Purpose: Wine export specification for `wuapi.dll`.
- Important symbols/configuration: Private stdcall exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- Dependencies: Wine loader/spec system and corresponding implementation symbols in linked objects or shared infrastructure.
- Integration role: Declares COM server entrypoints visible from the DLL boundary.
- Risks: Exported but unimplemented/mismatched signatures elsewhere would fail at runtime; marked `-private` limits public forwarding expectations.
- Study notes: Use alongside `main.c` and registration scripts to confirm activation pipeline completeness.

### `sources/gaming/wine/dlls/wuapi/wuapi_private.h`
- Purpose: Internal header exposing factory constructors across compilation units.
- Important symbols/configuration: `extern HRESULT ..._create(LPVOID *ppObj)` declarations for six COM classes.
- Dependencies: Shared inclusion from `main.c` and session/subobject files.
- Integration role: Keeps object creation decoupled from class-factory dispatch and session creation methods.
- Risks: `LPVOID*` weak typing can hide interface mismatch errors until runtime `QueryInterface`.
- Study notes: Converting to strongly typed factory signatures would improve compile-time safety but requires coordinated refactor.

### `sources/gaming/wine/dlls/wuapi/wuapi_tlb.idl`
- Purpose: Typelib build unit for wuapi automation metadata.
- Important symbols/configuration: `#pragma makedep regtypelib`; includes canonical `wuapi.idl`.
- Dependencies: MIDL/Wine IDL tooling and upstream `wuapi.idl` definitions.
- Integration role: Ensures typelib registration/build artifact generation for COM automation clients.
- Risks: If `wuapi.idl` interface definitions diverge from C vtables, automation and vtable clients may observe inconsistent behavior.
- Study notes: Treat this as metadata bridge; verify interface UUID/method order alignment when adding implementations.

