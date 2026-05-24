# Research: sources/gaming/wine/dlls/vidreszr/vidreszr.spec

Source group: `group-019596-e75a6138c16a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vidreszr/Makefile.in`
- **Purpose**: Build definition for Wine’s `vidreszr.dll`, declaring module name, imported DLL interfaces, and source inputs.
- **Important symbols/config**:
  - `MODULE = vidreszr.dll`
  - `IMPORTS = combase mfplat msdmo mfuuid dmoguids strmiids wmcodecdspuuid uuid`
  - `SOURCES = vidreszr.c vidreszr.idl`
- **Dependencies**: Pulls COM base, Media Foundation (`mfplat`/`mfuuid`), DMO (`msdmo`/`dmoguids`), DirectShow GUIDs (`strmiids`), codec DSP UUID set.
- **Integration role**: Connects this DLL into Wine’s build + registration resource pipeline; ensures IDL-generated registration artifacts are included.
- **Risks**: Import list and implementation can drift (build succeeds but runtime registration/functionality incomplete if required imports change).
- **Study notes**: `vidreszr` is currently mostly a registration/identity shell, not a transformer implementation.

## `sources/gaming/wine/dlls/vidreszr/vidreszr.c`
- **Purpose**: Implements DLL entry exports for COM class lookup and server register/unregister; registers `CResizerDMO` as both MF Transform and legacy DMO video effect.
- **Important symbols/config**:
  - `DllGetClassObject`: always returns `CLASS_E_CLASSNOTAVAILABLE` and logs unknown CLSID (`FIXME`).
  - `DllRegisterServer` / `DllUnregisterServer`: call `__wine_register_resources`/`__wine_unregister_resources`, plus `MFTRegister`/`MFTUnregister` and `DMORegister`/`DMOUnregister`.
  - GUID/media format definitions include `MFVideoFormat_ABGR32`, `DMOVideoFormat_RGB*` mappings via D3D9 format codes.
  - Registered class/category: `CLSID_CResizerDMO` in `MFT_CATEGORY_VIDEO_EFFECT` and `DMOCATEGORY_VIDEO_EFFECT`.
  - Input/output type tables enumerate many YUV/RGB subtypes; outputs are a subset of inputs.
- **Dependencies**: Win32 base + COM, D3D9 format constants, Media Foundation (`mfapi`), DMO/DirectShow media type constants (`dmoreg`, `dshow`, `wmcodecdsp`), Wine resource registration helpers.
- **Integration role**: Makes the CLSID discoverable to MF/DMO enumeration so apps can see a “Resizer” effect in capability scans.
- **Risks**:
  - No class factory/object implementation exposed via `DllGetClassObject`; activation likely fails even though registration succeeds.
  - Type registration may over-advertise capabilities not actually implemented by runtime objects.
  - Register/unregister path is fail-fast; partial registration rollback is not handled.
- **Study notes**: This file appears focused on compatibility metadata and registry presence, not functional resizing behavior.

## `sources/gaming/wine/dlls/vidreszr/vidreszr.idl`
- **Purpose**: Defines COM coclass identity and registration metadata for `CResizerDMO`.
- **Important symbols/config**:
  - `#pragma makedep register` triggers registration data generation in Wine build.
  - `coclass CResizerDMO` with `threading(both)` and UUID `1ea1ea14-48f4-4054-ad1a-e8aee10ac805`.
- **Dependencies**: Consumed by Wine IDL tooling and used by registration helpers invoked from `DllRegisterServer`.
- **Integration role**: Supplies authoritative CLSID/threading model used in COM registration and by `MFTRegister`/`DMORegister`.
- **Risks**: Any UUID/threading mismatch against implementation or external expectations breaks activation/interop.
- **Study notes**: IDL contains only coclass metadata; no interfaces defined here.

## `sources/gaming/wine/dlls/vidreszr/vidreszr.spec`
- **Purpose**: Wine export spec for private DLL entry points.
- **Important symbols/config**:
  - Exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` as `-private stdcall`.
- **Dependencies**: Must align with actual C symbol availability and expected COM server contract.
- **Integration role**: Controls loader-visible entrypoints used by COM/registration infrastructure.
- **Risks**:
  - `DllCanUnloadNow` is declared here but not present in the provided C file; likely resolved elsewhere or currently a potential linkage/behavior gap.
  - Spec/C mismatch can cause runtime failures despite successful build in some configurations.
- **Study notes**: The `-private` scope indicates these are internal/runtime-use exports, not general public API surface.

