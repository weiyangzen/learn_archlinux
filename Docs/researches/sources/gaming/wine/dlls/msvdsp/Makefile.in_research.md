# Research: sources/gaming/wine/dlls/msvdsp/Makefile.in

Source group: `group-019189-b82dddc21239`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvdsp/Makefile.in`
- **Purpose**: Defines build metadata for `msvdsp.dll` in Wine.
- **Important symbols/configuration**:
  - `MODULE = msvdsp.dll`
  - `IMPORTS = combase mfplat msdmo mfuuid dmoguids strmiids wmcodecdspuuid uuid`
  - `SOURCES = msvdsp.c msvdsp.idl`
- **Dependencies**: Pulls COM, Media Foundation (`mfplat`), DMO (`msdmo`), and GUID libraries needed for registration and media type/category IDs.
- **Integration role**: Wires C implementation + IDL-generated registration resources into a DLL that exports COM server entry points.
- **Risks**: Import list suggests registration-focused module; if runtime class implementation is expected here, build setup alone does not provide it.
- **Study notes**: Compare with other Wine media DLL Makefiles to see whether similar modules are “registration stubs” or full COM object providers.

### `sources/gaming/wine/dlls/msvdsp/msvdsp.c`
- **Purpose**: Implements DLL entry points for class object query and server register/unregister for video DSP transforms.
- **Important symbols/configuration**:
  - `DllGetClassObject`: always returns `CLASS_E_CLASSNOTAVAILABLE` and logs unknown CLSID.
  - `DllRegisterServer` / `DllUnregisterServer`: calls `__wine_register_resources` / `__wine_unregister_resources`, then registers/unregisters:
    - MFT: `CLSID_CFrameRateConvertDmo`, `CLSID_CColorControlDmo` in `MFT_CATEGORY_VIDEO_EFFECT`
    - DMO: same CLSIDs in `DMOCATEGORY_VIDEO_EFFECT`
  - Large static type tables:
    - `MFT_REGISTER_TYPE_INFO` input/output formats
    - `DMO_PARTIAL_MEDIATYPE` input/output formats
  - Custom GUID definitions bridge MF/DMO video formats (e.g., RGB variants via D3D format codes).
- **Dependencies**: Headers and APIs from D3D9, DShow/DMO, Media Foundation, COM/RPC proxy, and Wine debug/registration helpers.
- **Integration role**: Advertises transform capabilities to MF and DMO enumeration systems; likely enables app compatibility by making expected DSP classes discoverable.
- **Risks**:
  - **Major functional gap**: No class factory/object creation in `DllGetClassObject`; clients instantiating these CLSIDs may fail even though registration succeeds.
  - Registration names/capabilities may over-promise if no backing transform implementation exists elsewhere.
  - Register/unregister is fail-fast; partial success can leave inconsistent system state if a later step fails.
- **Study notes**:
  - Verify where/if actual COM classes for these CLSIDs are implemented in Wine.
  - Check native Windows behavior for accepted media subtype matrices; mismatches can affect pipeline negotiation.
  - Confirm the comment tags (`msvproc.@`, `colorcnv.@`) are intentional or copied from related modules.

### `sources/gaming/wine/dlls/msvdsp/msvdsp.idl`
- **Purpose**: Declares COM coclasses and registration metadata for the two DSP CLSIDs.
- **Important symbols/configuration**:
  - `#pragma makedep register` indicates generation of registration resources.
  - `coclass CFrameRateConvertDmo` with UUID `01f36ce2-0907-4d8b-979d-f151be91c883`
  - `coclass CColorControlDmo` with UUID `798059f0-89ca-4160-b325-aeb48efe4f9a`
  - `threading(both)` for both coclasses.
- **Dependencies**: Consumed by Wine build tooling to emit COM registration artifacts used by `__wine_register_resources`.
- **Integration role**: Provides canonical CLSID definitions synchronized with runtime registration code.
- **Risks**: IDL-only coclass declarations do not imply implementation; threading model declaration may be misleading if no object exists.
- **Study notes**: Cross-check these UUIDs against `wmcodecdsp.h`/Windows references for correctness and compatibility expectations.

### `sources/gaming/wine/dlls/msvdsp/msvdsp.spec`
- **Purpose**: Declares exported DLL entry points and visibility for Wine loader.
- **Important symbols/configuration**:
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**: Must match implemented symbols (directly or via Wine-provided defaults/stubs at link time).
- **Integration role**: Enables COM registration tooling and COM activation path to call standard server exports.
- **Risks**:
  - `DllCanUnloadNow` is exported but not shown in provided C file; potential unresolved symbol or external provision should be verified.
  - Marking exports `-private` may limit external visibility expectations to Wine internals.
- **Study notes**: Inspect final link map / neighboring modules to confirm where `DllCanUnloadNow` comes from and whether behavior matches COM conventions.

