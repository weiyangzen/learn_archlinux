# Research: sources/gaming/wine/dlls/mmcndmgr/mmcndmgr.spec

Source group: `group-019029-91f635966d3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mmcndmgr/Makefile.in`
- **Purpose**: Build definition for Wine’s `mmcndmgr.dll` module (MMC node manager-related COM DLL surface).
- **Important configuration/symbols**:
  - `MODULE = mmcndmgr.dll`
  - `IMPORTS = uuid oleaut32 ole32 user32` (COM/OLE + GUID + UI runtime deps)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when present)
  - `SOURCES = mmcndmgr.c mmcndmgr.idl`
- **Dependencies**: Wine build system, OLE/COM libraries, and IDL generation pipeline.
- **Integration role**: Wires C implementation + typelib/IDL metadata into a loadable Wine DLL with COM exports.
- **Risks/limitations**:
  - `--prefer-native` can mask Wine implementation gaps and change runtime behavior depending on host DLL availability.
  - Minimal source set suggests intentionally narrow implementation footprint.
- **Study notes**:
  - Verify how `prefer-native` is resolved in the prefix and whether app compatibility depends on native override behavior.

---

### `sources/gaming/wine/dlls/mmcndmgr/mmcndmgr.c`
- **Purpose**: Minimal COM server implementation exposing class object creation for `CLSID_MMCVersionInfo` and returning an `IMMCVersionInfo` object.
- **Important symbols**:
  - `mmcversion_QueryInterface/AddRef/Release/GetMMCVersion`
  - `mmcversionVtbl`, static singleton `mmcVersionInfo`
  - Class factory methods: `ClassFactory_*`
  - Exported `DllGetClassObject`
  - `WINE_DEFAULT_DEBUG_CHANNEL(mmc)`
- **Behavior details**:
  - `QueryInterface` supports only `IID_IMMCVersionInfo` and `IID_IUnknown`.
  - `GetMMCVersion` returns hardcoded version `3.0`.
  - `AddRef/Release` are non-counting constants (`2`/`1`) for both object and class factory.
  - `ClassFactory_CreateInstance` ignores aggregation (`outer`) and directly QIs singleton.
- **Dependencies**:
  - Headers: Win32/OLE (`ole2.h`, `rpcproxy.h`), MMC definitions (`mmc.h` + `initguid.h`), Wine debug infra.
  - COM ABI contracts via `IClassFactory`/`IUnknown`.
- **Integration role**:
  - Implements one COM activatable class behind `DllGetClassObject`; consumed by callers expecting MMC version info.
  - Pairs with `.spec` export of `DllGetClassObject`.
- **Risks/limitations**:
  - Stub-like lifetime management (fake refcounts) is non-standard; fine for singleton stub but fragile if stateful behavior is later added.
  - No `CLASS_E_NOAGGREGATION` handling for non-`NULL` `outer`.
  - Only one CLSID and limited interfaces; unsupported paths return `CLASS_E_CLASSNOTAVAILABLE`/`E_NOINTERFACE`.
  - Hardcoded MMC version may diverge from app expectations.
- **Study notes**:
  - Compare with native MMCVersionInfo behavior (aggregation, refcount semantics, reported version by OS generation).
  - Check whether any callers rely on `DllCanUnloadNow` coherence with object lifetimes (not implemented here).

---

### `sources/gaming/wine/dlls/mmcndmgr/mmcndmgr.idl`
- **Purpose**: IDL anchor for typelib/registration metadata generation, reusing MMC interface definitions.
- **Important symbols/configuration**:
  - `#pragma makedep regtypelib` (build-time typelib dependency/registration handling)
  - `#include "mmc.idl"` (imports canonical MMC COM contracts)
- **Dependencies**: MIDL/Wine IDL toolchain and upstream `mmc.idl`.
- **Integration role**: Ensures DLL participates in COM type metadata pipeline without redefining interfaces locally.
- **Risks/limitations**:
  - Thin wrapper means versioning/compatibility fully inherited from `mmc.idl`.
  - Any drift in `mmc.idl` impacts this DLL’s typelib behavior.
- **Study notes**:
  - Locate generated typelib/registry artifacts to confirm which coclasses/interfaces are actually registered for `mmcndmgr`.

---

### `sources/gaming/wine/dlls/mmcndmgr/mmcndmgr.spec`
- **Purpose**: Declares exported entry points/stubs for the DLL in Wine’s spec format.
- **Important symbols**:
  - Private COM exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`
  - Stubs: `CreateExecutivePlatform`, `GetAllocCounters` (`win64`) / `_GetAllocCounters@0` (`win32`)
- **Dependencies**: Wine loader/spec linker and corresponding C implementations (or auto-stubs).
- **Integration role**:
  - Makes DLL discoverable as a COM server and preserves expected export surface for consumers.
  - Architecture-specific stub naming handles stdcall decoration differences.
- **Risks/limitations**:
  - Several exports are stubs; functionality likely incomplete for software expecting full native behavior.
  - `DllCanUnloadNow/Register/Unregister` are exported but not implemented in shown C file, so behavior depends on Wine defaults/generated stubs.
- **Study notes**:
  - Trace where `DllRegisterServer`/`DllUnregisterServer` resolve (shared helper vs stub) to understand COM registration story.
  - Check consumers of `CreateExecutivePlatform`/alloc counters to assess compatibility impact.

