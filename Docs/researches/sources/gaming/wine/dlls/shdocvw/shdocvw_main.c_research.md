# Research: sources/gaming/wine/dlls/shdocvw/shdocvw_main.c

Source group: `group-019434-e1f387096bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shdocvw/Makefile.in`
- **Purpose**: Build definition for `shdocvw.dll` in Wine.
- **Important config/symbols**:
  - `MODULE = shdocvw.dll`, `IMPORTLIB = shdocvw`.
  - Static imports: `uuid`, `shlwapi`, `advapi32`.
  - Delay-load imports: `version`, `ole32`, `oleaut32`, `ieframe`.
  - Version metadata: `VER_PRODUCTVERSION = 6,0,2900,2180`, `VER_OLESELFREGISTER = 1`.
  - Sources: `shdocvw_main.c`, `shdocvw_v1.idl`, `shlinstobj.c`.
- **Dependencies**: Core shell/COM/runtime DLLs plus late binding to `ieframe` for IE-related class/object forwarding.
- **Integration role**: Declares this DLL as a compatibility shim with COM registration behavior and IE-era version identity.
- **Risks**: Delay-import failures at runtime can surface as class/object unavailability; version metadata may affect app compatibility heuristics.
- **Study notes**: Build file suggests mixed strategy: direct Wine implementations + forwarding/stubs to match legacy export surface.

### FILE: `sources/gaming/wine/dlls/shdocvw/shdocvw.h`
- **Purpose**: Shared internal header for this DLL.
- **Important symbols/configuration**:
  - `SHDOCVW_GetShellInstanceObjectClassObject(...)` entry for shell instance object factory path.
  - Global module lifetime counter: `extern LONG SHDOCVW_refCount`.
  - Inline helpers: `SHDOCVW_LockModule()` / `SHDOCVW_UnlockModule()` using `InterlockedIncrement/Decrement`.
- **Dependencies**: Win32 base headers, OLE/COM (`ole2.h`), shell (`shlobj.h`), browser automation types (`exdisp.h`), Wine list utilities.
- **Integration role**: Central contract between `shdocvw_main.c` and `shlinstobj.c` for unload semantics and class-object fallback.
- **Risks**: Lifetime correctness depends on all COM-like objects using lock/unlock consistently.
- **Study notes**: Minimal API surface; most behavior is in C files.

### FILE: `sources/gaming/wine/dlls/shdocvw/shdocvw.spec`
- **Purpose**: Export table (name/ordinal/signature/stub/forward) for `shdocvw.dll`.
- **Important symbols/configuration**:
  - Private COM exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllGetVersion`, `DllInstall`, `DllRegisterServer`, `DllUnregisterServer`.
  - Explicit ordinal exports (101+), many marked `stub`.
  - Forwarded exports: e.g., `WhichPlatform -> shlwapi.WhichPlatform`, `OpenURL -> ieframe.OpenURL`.
- **Dependencies**: External behavior delegated to `shlwapi`/`ieframe`; many APIs intentionally unimplemented.
- **Integration role**: Preserves Windows-compatible ABI surface for apps that bind by ordinal/name.
- **Risks**:
  - High stub density means functional gaps despite successful dynamic linking.
  - Ordinal correctness is critical; mismatch breaks legacy callers.
- **Study notes**: This file is the compatibility contract; implementation files only cover a subset.

### FILE: `sources/gaming/wine/dlls/shdocvw/shdocvw_main.c`
- **Purpose**: Core DLL entrypoints, IE forwarding, selected compatibility helpers/stubs.
- **Important symbols/configuration**:
  - Globals: `SHDOCVW_refCount`, cached `ieframe_instance`, `SHDOCVW_hshell32`.
  - `DllGetClassObject`: forwards known CLSIDs (`WebBrowser`, `InternetShortcut`, `CUrlHistory`, `TaskbarList`, etc.) to `ieframe` via `DllGetClassObject`; otherwise falls back to shell instance object path.
  - `IEWinMain` (ordinal 101): loads ieframe ordinal `101`, ANSI->Unicode command-line conversion, calls forwarded main.
  - `DllMain`: frees cached module handles on process detach.
  - `DllCanUnloadNow`: tied to `SHDOCVW_refCount`.
  - Legacy/forward compatibility functions: `ShellDDEInit` via `shell32` ordinal `188`; stopwatch wrappers via `shlwapi` ordinals `241-244`; many stubs (`RunInstallUninstallStubs*`, `SHRestricted2W`, `DoFileDownload`, etc.).
- **Dependencies**: `ieframe.dll`, `shell32.dll`, `shlwapi.dll`, Win32/COM APIs, registry/internet headers.
- **Integration role**: Acts as bridge DLL: partial native implementation + dispatch layer to newer IE frame module.
- **Risks**:
  - Extensive stub returns (`E_NOTIMPL`, `FALSE`, placeholder values) can cause subtle app behavior failures.
  - Ordinal-based forwarding is brittle if upstream ordinal mapping changes.
  - Some functions return success-like values despite being non-functional (`ImportPrivacySettings` returns `TRUE` but clears flags).
- **Study notes**: Key runtime path is class-object routing; many APIs exist mainly for loader/API compatibility.

### FILE: `sources/gaming/wine/dlls/shdocvw/shdocvw_v1.idl`
- **Purpose**: Type library registration/dependency wrapper for v1 interfaces.
- **Important symbols/configuration**:
  - `#pragma makedep regtypelib` indicates typelib build/registration dependency.
  - Includes `exdisp.idl`.
- **Dependencies**: `exdisp` (web browser automation COM definitions).
- **Integration role**: Ensures required COM type information is available/registered for consumers expecting SHDOCVW-era typelib context.
- **Risks**: Very thin file; behavior depends almost entirely on included IDL and build tooling.
- **Study notes**: No interface definitions here; it delegates to existing `exdisp` definitions.

### FILE: `sources/gaming/wine/dlls/shdocvw/shlinstobj.c`
- **Purpose**: Implements “Shell Instance Objects” fallback class factory driven by registry `Instance` + `InitPropertyBag`.
- **Important symbols/configuration**:
  - `RegistryPropertyBag` (`IPropertyBag`) reads registry values and exposes them as variants.
  - `InstanceObjectFactory` (`IClassFactory`) creates target CLSID object, loads it through `IPersistPropertyBag_Load`, then QIs requested interface.
  - `SHDOCVW_GetShellInstanceObjectClassObject(...)`: orchestrates registry lookup:
    - `HKCR\CLSID\{requested}\Instance`
    - reads `CLSID` value for actual class
    - opens `InitPropertyBag` key
    - builds property bag + class factory.
- **Dependencies**: COM (`IClassFactory`, `IPropertyBag`, `IPersistPropertyBag`, `CoCreateInstance`), registry APIs, OLE automation conversion (`VariantChangeTypeEx`), shared module lock/unlock.
- **Integration role**: Secondary class resolution path used by `DllGetClassObject` when CLSID is not explicitly handled in `shdocvw_main.c`.
- **Risks**:
  - Supports only property-bag init path; stream-based shell instance initialization is not implemented (returns class-not-available).
  - `RegistryPropertyBag_Read` assumes string-like registry values and always starts as `VT_BSTR`; non-string types may convert poorly.
  - Correct unload depends on balanced refcount + lock server usage.
- **Study notes**: This is the most substantive native implementation in this module; it provides real COM activation behavior beyond stubs/forwards.

