# Research: sources/gaming/wine/dlls/colorcnv/colorcnv.spec

Source group: `group-018516-3b680ef0cdda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/colorcnv/Makefile.in`
- **Purpose**: Defines Wine module build inputs for `colorcnv.dll`.
- **Important configuration**:
  - `MODULE = colorcnv.dll`
  - `SOURCES = colorcnv.c colorcnv.idl`
  - `IMPORTS = combase mfplat msdmo mfuuid dmoguids strmiids wmcodecdspuuid uuid`
- **Dependencies**: Pulls in COM base services plus Media Foundation (`mfplat`/`mfuuid`) and DMO/DirectShow GUID libraries (`msdmo`, `dmoguids`, `strmiids`, `wmcodecdspuuid`).
- **Integration role**: Connects this DLL into Wine’s media stack so registration and COM activation code in `colorcnv.c` links against MF/DMO APIs and GUID sets.
- **Risks**: Missing or mismatched import libs will break build/link or cause unresolved registration/runtime symbols.
- **Study notes**: This file indicates the DLL is mostly a registration/COM glue layer rather than a standalone conversion engine.

## `sources/gaming/wine/dlls/colorcnv/colorcnv.c`
- **Purpose**: Implements COM class-object exposure and MF/DMO registration lifecycle for `CLSID_CColorConvertDMO`.
- **Important symbols/configuration**:
  - Custom GUID aliases for pixel formats (`DMOVideoFormat_RGB32`, `RGB24`, `RGB565`, `RGB555`, `RGB8`) and `MFVideoFormat_ABGR32`.
  - `DllGetClassObject`: returns class factory only for `CLSID_CColorConvertDMO`.
  - `color_converter_factory_CreateInstance`: delegates object creation to `CLSID_wg_color_converter` via `CoCreateInstance`.
  - `DllRegisterServer`: registers Wine resources, MF transform (`MFTRegister`), and DMO (`DMORegister`) with explicit input/output format tables.
  - `DllUnregisterServer`: symmetric cleanup via `__wine_unregister_resources`, `MFTUnregister`, `DMOUnregister`.
- **Dependencies**:
  - COM (`IClassFactory`, `CoCreateInstance`), MF (`MFTRegister`/`MFTUnregister`), DMO (`DMORegister`/`DMOUnregister`), Wine resource registration helpers.
  - Headers include `d3d9.h`, `dmoreg.h`, `dshow.h`, `mfapi.h`, `wmcodecdsp.h`, indicating cross-API media compatibility handling.
- **Integration role**:
  - Acts as an adapter/registration bridge so Wine exposes a Color Converter as both MF Transform and legacy DMO.
  - Actual converter implementation appears external (`CLSID_wg_color_converter`), with this DLL brokering activation and discoverability.
- **Risks**:
  - Registration is multi-step and not rollback-safe; partial failure can leave inconsistent MF/DMO/resource state.
  - Factory `AddRef/Release` are stubbed constants (non-owning singleton pattern); safe only if lifetime assumptions hold.
  - Supported format lists differ between input/output (some formats input-only), which can surprise callers expecting symmetry.
- **Study notes**:
  - Compare this with other Wine media bridge DLLs to validate expected partial-registration behavior.
  - Track where `CLSID_wg_color_converter` is implemented to understand conversion quality/perf and feature completeness.

## `sources/gaming/wine/dlls/colorcnv/colorcnv.idl`
- **Purpose**: Declares COM coclass metadata for `CColorConvertDMO`.
- **Important symbols/configuration**:
  - `uuid(98230571-0087-4204-b020-3282538e57d3)` for coclass identity.
  - `threading(both)` indicates apartment-model compatibility.
  - `#pragma makedep register` ties IDL output into registration build/dependency flow.
- **Dependencies**: Consumed by Wine IDL/build tooling to produce COM registration artifacts tied to runtime exports.
- **Integration role**: Provides the canonical class identity used by `DllGetClassObject`/registration paths.
- **Risks**: UUID drift between IDL and C-side expectations would break activation/registration correctness.
- **Study notes**: Minimal IDL (no interfaces) reinforces that behavior is provided by delegated class implementation, not directly defined here.

## `sources/gaming/wine/dlls/colorcnv/colorcnv.spec`
- **Purpose**: Declares exported DLL entry points for Wine loader.
- **Important symbols/configuration**:
  - Private stdcall exports: `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**: Must match actual function signatures in `colorcnv.c` and Wine export conventions.
- **Integration role**: Enables COM activation and install/uninstall registration hooks to be callable by Wine/COM infrastructure.
- **Risks**: Signature or naming mismatch here would cause runtime export resolution failures.
- **Study notes**: Only core COM registration exports are exposed, consistent with a thin registration/activation wrapper DLL.

