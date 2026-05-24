# Research: sources/gaming/wine/dlls/atl110/Makefile.in

Source group: `group-018480-2e9f0db94420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/atl110/Makefile.in`

**Purpose**
Build definition for Wine’s `atl110.dll` (ATL 11.0 compatibility layer), wiring shared ATL sources into a versioned DLL module.

**Important symbols / configuration**
- `MODULE = atl110.dll`: output PE module name.
- `IMPORTLIB = atl110`: import library name for link-time symbol resolution.
- `IMPORTS = oleaut32 ole32 user32 gdi32 advapi32 uuid shlwapi`: required runtime DLL imports, mainly COM/OLE + Win32 UI/registry/helpers.
- `EXTRADEFS = -D_ATL_VER=_ATL_VER_110`: compile-time ATL version macro forcing ATL 11 behavior paths.
- `PARENTSRC = ../atl`: reuses common ATL implementation from parent ATL directory.
- `SOURCES = atl.c atl_ax.c atl_lib.idl registrar.c`: core ATL runtime, ATL ActiveX hosting, IDL/type definitions, registrar support.

**Dependencies**
- Build-time depends on Wine build system conventions (`MODULE`, `IMPORTS`, `PARENTSRC` semantics).
- Runtime depends heavily on COM/OLE stack (`ole32`, `oleaut32`) and shell/registry/UI APIs.

**Integration role**
- Acts as a versioned ATL shim used by apps expecting `atl110.dll`.
- Likely shares most logic with generic ATL implementation while specializing version macros and exports.

**Risks**
- Version macro mismatch (`_ATL_VER_110`) can cause behavioral differences vs native ATL11.
- Import list drift could break COM registration, ActiveX hosting, or UI-related ATL helpers.
- Shared-source (`PARENTSRC`) changes may unintentionally affect multiple ATL version DLLs.

**Study notes**
- Cross-check with other ATL version directories (e.g., `atl100`, `atl120`) to identify intentional version deltas.
- Trace where `atl_lib.idl` outputs are consumed (type library/proxy registration behavior).


## `sources/gaming/wine/dlls/atl110/atl110.spec`

**Purpose**
Export table for `atl110.dll`; defines ordinals, calling conventions, and implemented vs stubbed ATL APIs exposed to Windows binaries.

**Important symbols / configuration**
- Ordinal-based `stdcall` exports for ATL COM/module lifecycle, marshalling, ActiveX hosting, persistence helpers, registry updates, and per-user registration.
- Key export groups:
  - COM module lifecycle: `AtlComModuleGetClassObject`, `AtlComModuleRegisterClassObjects`, `AtlComModuleRevokeClassObjects`, `AtlComModuleUnregisterServer`.
  - COM pointer/marshalling helpers: `AtlAdvise`, `AtlUnadvise`, `AtlMarshalPtrInProc`, `AtlUnmarshalPtr`, `AtlInternalQueryInterface`.
  - ActiveX hosting/UI: `AtlAxCreateControl*`, `AtlAxAttachControl`, `AtlAxGetControl`, `AtlAxGetHost`, dialog helpers.
  - Persistence: `AtlIPersistStreamInit_*`, `AtlIPersistPropertyBag_*`.
  - Module bootstrap/teardown-ish: `AtlWinModuleInit`, `AtlModuleAddTermFunc`, `AtlCallTermFunc`.
- Explicit `stub` exports indicate unimplemented APIs in Wine:
  - `AtlSetErrorInfo`
  - `AtlDevModeW2A`
  - `AtlWinModuleRegisterWndClassInfoW/A`
  - `AtlWinModuleRegisterClassExW/A`
  - `AtlWinModuleTerm`

**Dependencies**
- Exported APIs align with ATL consumers that load by ordinal/name; correctness depends on exact signatures and ordinals.
- Coupled to implementations in shared ATL C sources and COM/Win32 imported DLLs.

**Integration role**
- Compatibility contract boundary between Windows ATL-dependent apps and Wine ATL implementation.
- Critical for binary compatibility because many clients rely on ordinal stability and ATL behavior nuances.

**Risks**
- Stubbed functions can cause runtime feature gaps or hard failures in apps needing those code paths.
- Ordinal/signature mistakes are high-impact ABI breaks.
- Partial module lifecycle coverage (`AtlWinModuleTerm` stub) may create shutdown/resource-leak edge cases.

**Study notes**
- Prioritize mapping each export to implementation status in `atl.c`/`atl_ax.c`/`registrar.c`.
- Compare this spec against native ATL110 export list to detect missing/extra ordinals.
- Test focus areas: ActiveX hosting paths, COM registration/unregistration, and persistence round-trips.

