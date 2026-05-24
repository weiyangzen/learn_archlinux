# Research: sources/gaming/wine/dlls/atl/atl_classes.idl

Source group: `group-018476-54c940f62744`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/atl/Makefile.in`
- **Purpose:** Build recipe for Wine’s `atl.dll` (ATL runtime shim/implementation).
- **Important symbols/config:** `MODULE=atl.dll`, `IMPORTLIB=atl`, `EXTRADEFS=-D_ATL_VER=_ATL_VER_30` (compile-time ATL version baseline), and source set (`atl.c`, `atl30.c`, `atl_ax.c`, IDLs, `registrar.c`).
- **Dependencies:** Links to `uuid`, `oleaut32`, `ole32`, `user32`, `gdi32`, `advapi32`, `shlwapi`, matching COM/OLE/UI/registry/path helpers used in code.
- **Integration role:** Defines the module surface and compilation unit composition; ATL version macro gates large parts of behavior in C files.
- **Risks:** Hardwiring `_ATL_VER_30` can leave newer ATL paths conditionally compiled but not active unless adjusted in build config.
- **Study notes:** Start here to understand which source files are authoritative vs generated (`*.idl` impact class/type-lib registration artifacts).

## `sources/gaming/wine/dlls/atl/atl.c`
- **Purpose:** Core ATL helper exports: COM connection-point helpers, object-map/class-object plumbing, type-lib loading, category registration, wait loop, version/reporting, and process attach/detach handling.
- **Important symbols/config:** `catreg` singleton (`ICatRegister*`), `ATLVer1Size` compatibility checks, `AtlInternalQueryInterface`, `AtlComModule*` family, `AtlRegisterClassCategoriesHelper`, `AtlGetObjectSourceInterface`, many `_ATL_VER`-gated branches.
- **Dependencies:** COM (`IUnknown`, `ITypeLib`, `IProvideClassInfo2`, `IPersist`), Win32 sync/UI (`CriticalSection`, message loop), registry APIs, OLE type-lib APIs.
- **Integration role:** Implements most exports listed in `.spec`; shared utility layer used by both legacy module-style (`atl30.c`) and newer ATL COM-module paths.
- **Risks:** Several stubs/semi-stubs return success/failure placeholders (`AtlMarshalPtrInProc`, persist load/save helpers, per-user registration), so behavior may diverge from native ATL; global `catreg` lifecycle is process-global and lightly synchronized.
- **Study notes:** Track version guards carefully (`_ATL_VER <=/_>`) since function semantics vary by ATL generation and object map layout.

## `sources/gaming/wine/dlls/atl/atl.spec`
- **Purpose:** Export table and ordinals for `atl.dll`.
- **Important symbols/config:** Ordinal-to-function mapping (e.g., `AtlAdvise`=10, `AtlWaitWithMessageLoop`=24, `AtlModuleLoadTypeLib`=56); marks private DLL entry exports and explicit `stub` entries.
- **Dependencies:** Must match implemented signatures/calling conventions in C sources.
- **Integration role:** ABI contract for consumers expecting ATL ordinals/names.
- **Risks:** Declared stubs (`AtlSetErrorInfo`, `AtlDevModeW2A`, etc.) indicate intentionally missing behavior; ordinal mismatches would break binary compatibility.
- **Study notes:** Use this file to prioritize implementation gaps and confirm whether behavior failures are due to unimplemented exports vs runtime bugs.

## `sources/gaming/wine/dlls/atl/atl30.c`
- **Purpose:** ATL 3.0-style module APIs (`AtlModule*`) and `DllGetClassObject` path for `CLSID_Registrar`.
- **Important symbols/config:** `AtlModuleInit`, `AtlModuleRegisterServer`, `AtlModuleGetClassObject`, `get_objmap_entry` (handles V1 vs newer struct layout), `RegistrarCF` class factory.
- **Dependencies:** COM class registration APIs, ATL object map callbacks (`pfnGetClassObject`, `pfnUpdateRegistry`), critical sections, type-lib helpers from `atl.c`.
- **Integration role:** Backward-compatible module lifecycle and class factory handling for older ATL consumers; bridges registry/type-lib registration and object map iteration.
- **Risks:** Some key exports are stubs or fail (`AtlModuleRevokeClassObjects`, `AtlModuleUnregisterServer`, `AtlModuleUnregisterServerEx` semi-stub), and `AtlModuleRegisterClassObjects` always returns `S_OK` even after per-object failures (warns only).
- **Study notes:** Distinguish “module-wide success code” from per-object outcomes; native parity may require stricter error propagation.

## `sources/gaming/wine/dlls/atl/atl_ax.c`
- **Purpose:** ActiveX hosting layer (`AtlAx*`): window class init, control creation/attach, host container implementation, dialog-template conversion for embedded ActiveX controls.
- **Important symbols/config:** `IOCS` host object implementing `IOleClientSite`, `IOleContainer`, `IOleInPlaceSiteWindowless`, `IOleInPlaceFrame`, `IOleControlSite`; `AtlAxWinInit`; `AtlAxCreateControlLicEx`; `AX_ConvertDialogTemplate`.
- **Dependencies:** OLE/COM (`IOleObject`, `IPersistStreamInit`, `IWebBrowser2`, in-place activation interfaces), Win32 windowing/subclassing, `shlwapi` URL helpers.
- **Integration role:** Enables ATL-hosted controls in windows/dialogs and `AtlAxWin*` class semantics expected by apps.
- **Risks:** Many interface methods are `E_NOTIMPL` stubs; possible behavioral gaps in complex in-place/windowless controls; URL handling path has potential object-lifetime fragility and limited `mshtml:` support.
- **Study notes:** IOCS attach/detach and wndproc subclass chain are central; verify control lifetime and message handling first when debugging host issues.

## `sources/gaming/wine/dlls/atl/atl_classes.idl`
- **Purpose:** Declares ATL COM coclass metadata for `Registrar`.
- **Important symbols/config:** `coclass Registrar { interface IRegistrar; }`, CLSID `44ec053a-400f-11d0-9dcd-00a0c90391d3`, `progid("ATL.Registrar")`, `threading(both)`.
- **Dependencies:** `IRegistrar` interface definition (from ATL interface IDL set).
- **Integration role:** Drives COM class registration/type metadata generation for the registrar component used by ATL registry scripts.
- **Risks:** Metadata/implementation mismatch would break COM activation or scripting expectations.
- **Study notes:** Cross-check CLSID/progid against `DllGetClassObject` support in `atl30.c`.

## `sources/gaming/wine/dlls/atl/atl_lib.idl`
- **Purpose:** Defines ATL type library (`ATLLib`) identity and exposed interface declarations.
- **Important symbols/config:** Library UUID `44ec0535-400f-11d0-9dcd-00a0c90391d3`, `version(1.0)`, imports `atliface.idl` and `stdole2.tlb`, declares `IDocHostUIHandlerDispatch`, `IAxWinAmbientDispatch`, `IAxWinAmbientDispatchEx`.
- **Dependencies:** MIDL/type-lib generation toolchain and imported IDLs/TLB.
- **Integration role:** Supplies typelib used by registration and introspection paths (`AtlLoadTypeLib`, register/unregister typelib flows).
- **Risks:** If typelib resources are missing/inconsistent with runtime interfaces, registration and automation clients may fail.
- **Study notes:** Tie this to `AtlLoadTypeLib` fallback logic (`module path` vs `.tlb` suffix) in `atl.c`.

## `sources/gaming/wine/dlls/atl/registrar.c`
- **Purpose:** Implements `IRegistrar` and ATL registry-script processing (`.rgs`-style registration/unregistration with token replacement).
- **Important symbols/config:** `Registrar` object, replacement list (`rep_list`), parser helpers (`get_word`, `do_preprocess`, `do_process_key`, `do_process_root_key`), entry points `AtlCreateRegistrar` and `AtlUpdateRegistryFromResourceD`.
- **Dependencies:** Win32 registry APIs (`RegCreateKeyW`, `RegSetValueExW`, `RegDeleteTreeW`, etc.), resource/file loading, string conversion (`MultiByteToWideChar`), ATL map entries.
- **Integration role:** Backend for module/class registration routines; used by ATL registration exports and registrar COM class factory.
- **Risks:** Parser is permissive but brittle on malformed scripts; limited data types (`s`,`d`,`b`) and manual tokenization can produce partial failures; rollback on register failure is best-effort (`unregister` pass).
- **Study notes:** Good target for fuzz/negative testing (bad tokens, malformed hex, nested braces) because parser and registry mutation are tightly coupled.

