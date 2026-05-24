# Research: sources/gaming/wine/dlls/wiaservc/wiaservc_private.h

Source group: `group-019626-0a3d33441213`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wiaservc/Makefile.in`
- **Purpose:** Build script for `wiaservc.dll` in Wine.
- **Important symbols/configuration:** `MODULE = wiaservc.dll`; `IMPORTS = uuid ole32 advapi32`; `EXTRADLLFLAGS = -Wb,--prefer-native`; sources include COM/service code, resources, and IDL.
- **Dependencies:** COM/OLE (`ole32`, `uuid`) and service/registry APIs (`advapi32`).
- **Integration role:** Assembles the WIA service DLL and metadata pipeline (`.idl`, `.rc`) into a loadable module.
- **Risks:** `--prefer-native` can bias behavior toward native DLL precedence, which may mask Wine-side implementation gaps during mixed setups.
- **Study notes:** Track how this flag affects test environments that include native Windows components.

## `sources/gaming/wine/dlls/wiaservc/factory.c`
- **Purpose:** Implements COM class factory for `WiaDevMgr`.
- **Important symbols/configuration:** `WIASERVC_ClassFactory`; `WIASERVC_IClassFactory_*` methods; `CreateInstance` calls `wiadevmgr_Constructor`.
- **Dependencies:** COM interfaces (`IClassFactory`, `IUnknown`, `IWiaDevMgr`), GUID checks, internal header `wiaservc_private.h`.
- **Integration role:** Entry point used by COM activation to create `IWiaDevMgr` instances.
- **Risks:** `AddRef`/`Release` return constants (2/1), so factory lifetime is static/nonstandard; `LockServer` is `E_NOTIMPL`.
- **Study notes:** This is a minimal singleton-like factory pattern common in Wine service components.

## `sources/gaming/wine/dlls/wiaservc/rsrc.rc`
- **Purpose:** Resource script registering `wiaservc.rgs` for COM/registry setup.
- **Important symbols/configuration:** `1 WINE_REGISTRY wiaservc.rgs`; `@makedep` ensures dependency tracking.
- **Dependencies:** Wine resource/registration infrastructure.
- **Integration role:** Connects build output with registry script used by `DllRegisterServer`.
- **Risks:** Incorrect `.rgs` content directly affects COM activation/service binding.
- **Study notes:** Small file, but critical link between binary and registration state.

## `sources/gaming/wine/dlls/wiaservc/service.c`
- **Purpose:** Implements `ServiceMain` for WIA service (`stisvc`) hosted by service manager/svchost.
- **Important symbols/configuration:** `stop_event`; `SERVICE_STATUS_HANDLE status_handle`; `UpdateStatus`; `ServiceHandler`; `StartCount`; `CoRegisterClassObject(...CLSID_WiaDevMgr..., REGCLS_MULTIPLEUSE, &dwReg)`.
- **Dependencies:** Windows service APIs (`winsvc`), COM init/security/registration (`CoInitializeEx`, `CoInitializeSecurity`, `CoRegisterClassObject`).
- **Integration role:** Starts service lifecycle, exposes COM class object while running, revokes on stop.
- **Risks:** `CoInitializeSecurity`/COM failures abort startup; only stop/shutdown controls handled; typo-like naming (`StartCount`) may indicate legacy/incomplete cleanup.
- **Study notes:** Central runtime bridge between SCM service state and COM class availability.

## `sources/gaming/wine/dlls/wiaservc/wiadevmgr.c`
- **Purpose:** Implements `IWiaDevMgr` object and `IEnumWIA_DEV_INFO` enumerator skeleton.
- **Important symbols/configuration:** `wiadevmgr` struct with refcount; `enumwiadevinfo`; vtables `WIASERVC_IWiaDevMgr_Vtbl` and `EnumWIA_DEV_INFOVtbl`; constructor `wiadevmgr_Constructor`.
- **Dependencies:** COM base APIs, WIA interfaces from `wia_lh.h`, heap allocation/free, interlocked refcounting.
- **Integration role:** Core COM object instantiated by class factory; currently mostly scaffolding for WIA operations.
- **Risks:** Most methods are `E_NOTIMPL`; `EnumDeviceInfo` returns an enumerator object whose methods also mostly return `E_NOTIMPL`; callers may succeed at creation then fail functionally.
- **Study notes:** Good map of intended surface area: device enumeration, selection dialogs, image acquisition, event callback registration.

## `sources/gaming/wine/dlls/wiaservc/wiaservc.idl`
- **Purpose:** Declares COM coclass metadata for `WiaDevMgr`.
- **Important symbols/configuration:** `uuid(a1f4e726-8cf1-11d1-bf92-0060081ed811)`; `progid("WiaDevMgr.1")`; `vi_progid("WiaDevMgr")`; `interface IWiaDevMgr`; `#pragma makedep register`.
- **Dependencies:** MIDL/Wine IDL toolchain and WIA interface definitions.
- **Integration role:** Generates registration/type metadata consumed by registration and COM activation.
- **Risks:** UUID/progid mismatch would break activation compatibility; this file must stay aligned with `.rgs` and runtime registration.
- **Study notes:** CLSID here matches service registration artifacts.

## `sources/gaming/wine/dlls/wiaservc/wiaservc.rgs`
- **Purpose:** Registry script wiring CLSID/AppID to service-hosted activation.
- **Important symbols/configuration:** `AppID` and `CLSID` keys for `{A1F4E726-8CF1-11D1-BF92-0060081ED811}`; `LocalService = 'stisvc'`.
- **Dependencies:** Wine registry import during DLL registration.
- **Integration role:** Enables COM to launch/route `WiaDevMgr` via the `stisvc` service.
- **Risks:** Wrong service name or key placement prevents COM server startup.
- **Study notes:** Confirms this is configured as a local service COM server, not in-proc activation.

## `sources/gaming/wine/dlls/wiaservc/wiaservc.spec`
- **Purpose:** Export definition file for Wine DLL entry points.
- **Important symbols/configuration:** Private exports: `ServiceMain`, `DllRegisterServer`, `DllUnregisterServer`; many `wias*` exports marked `@ stub`.
- **Dependencies:** Wine loader/spec system; external callers expecting these symbols.
- **Integration role:** Defines ABI surface so callers can resolve expected WIA service helpers, even when unimplemented.
- **Risks:** Large stubbed API surface may satisfy linking but fail at runtime behavior; compatibility gaps likely for apps using advanced WIA helper routines.
- **Study notes:** Prioritize non-stub methods based on app telemetry if extending functionality.

## `sources/gaming/wine/dlls/wiaservc/wiaservc_private.h`
- **Purpose:** Internal shared declarations for factory and `IWiaDevMgr` implementation.
- **Important symbols/configuration:** `ClassFactoryImpl`; `extern WIASERVC_ClassFactory`; `wiadevmgr` struct with `LONG ref`; `wiadevmgr_Constructor`.
- **Dependencies:** COM interface types (`IClassFactory`, `IWiaDevMgr`).
- **Integration role:** Common contract between `factory.c`, `service.c`, and `wiadevmgr.c`.
- **Risks:** Minimal encapsulation; direct struct coupling means ABI/layout changes ripple across source files.
- **Study notes:** Header is intentionally small; all behavior lives in corresponding `.c` units.

