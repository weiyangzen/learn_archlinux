# Research: sources/gaming/wine/dlls/resampledmo/resampledmo.spec

Source group: `group-019372-84402f25cd2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/resampledmo/Makefile.in`
- **Purpose**: Defines a small Wine DLL module `resampledmo.dll` and its build inputs.
- **Important symbols/configuration**:
  - `MODULE = resampledmo.dll`
  - `IMPORTS = combase mfplat msdmo ... wmcodecdspuuid uuid` (COM + Media Foundation + DMO GUID/type libs)
  - `SOURCES = resampledmo.c resampledmo.idl`
- **Dependencies**: Explicitly couples this DLL to Media Foundation (`mfplat`), DMO (`msdmo`), COM (`combase`), and several GUID libraries (`mfuuid`, `dmoguids`, `strmiids`, `wmcodecdspuuid`).
- **Integration role**: Build glue so Wine exposes a resampler COM class and registration entry points using MF/DMO ecosystems.
- **Risks**: Import list is broad for a tiny wrapper; GUID/import drift can cause runtime registration or class activation failures.
- **Study notes**: Verify each import is actually required by symbols in `resampledmo.c` to keep dependency surface minimal.

## `sources/gaming/wine/dlls/resampledmo/resampledmo.c`
- **Purpose**: Implements COM class factory + DLL registration for `CLSID_CResamplerMediaObject`, acting as a wrapper/forwarder to an internal resampler class.
- **Important symbols/configuration**:
  - `resampler_factory_CreateInstance()` forwards activation to internal `CLSID_wg_resampler` via `CoCreateInstance`.
  - `DllGetClassObject()` only serves `CLSID_CResamplerMediaObject`; otherwise returns `CLASS_E_CLASSNOTAVAILABLE`.
  - `DllRegisterServer()`:
    - Calls `__wine_register_resources()`
    - Registers an MFT in `MFT_CATEGORY_AUDIO_EFFECT`
    - Registers a DMO in `DMOCATEGORY_AUDIO_EFFECT`
    - Advertises PCM + float audio types for in/out.
  - `DllUnregisterServer()` unregisters resources, MFT, and DMO.
  - Factory refcount methods are static/no-op style (`AddRef` returns 2, `Release` returns 1), typical for process-lifetime singleton factories.
- **Dependencies**:
  - COM runtime (`CoCreateInstance`, `IClassFactory`)
  - MF registration API (`MFTRegister`, `MFTUnregister`)
  - DMO registration API (`DMORegister`, `DMOUnregister`)
  - Wine resource registration helpers.
- **Integration role**: Compatibility layer so Windows apps asking for `CResamplerMediaObject` get Wine’s internal resampler implementation while still discoverable through both MF and legacy DMO enumeration paths.
- **Risks**:
  - Hard dependency on internal `CLSID_wg_resampler`; if that class is absent/unregistered, activation fails.
  - Registration sequence is not transactional; partial failures can leave mixed registered state.
  - `resampledmo.spec` exports `DllCanUnloadNow`, but it is not present in this source snippet; confirm where it is provided.
- **Study notes**: Trace class activation path from app CLSID request -> `DllGetClassObject` -> forwarded `CoCreateInstance` to understand where actual DSP behavior lives.

## `sources/gaming/wine/dlls/resampledmo/resampledmo.idl`
- **Purpose**: Declares the COM coclass metadata for registration/build tooling.
- **Important symbols/configuration**:
  - `#pragma makedep register` indicates registration metadata generation in Wine build flow.
  - `coclass CResamplerMediaObject` with UUID `f447b69e-1884-4a7e-8055-346f74d6edb3`.
  - `threading(both)` apartment model declaration.
- **Dependencies**: Consumed by Wine IDL/tooling to generate COM registration/resource data used by `__wine_register_resources()`.
- **Integration role**: Provides canonical CLSID/type registration definition that matches runtime checks in `DllGetClassObject`.
- **Risks**: UUID/threading mismatch with implementation or upstream expectations would break activation or COM behavior.
- **Study notes**: Confirm this UUID maps exactly to `CLSID_CResamplerMediaObject` used in code and external headers.

## `sources/gaming/wine/dlls/resampledmo/resampledmo.spec`
- **Purpose**: Declares private stdcall exports for Wine DLL entry points.
- **Important symbols/configuration**:
  - Exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` (`-private`).
- **Dependencies**: Must align with actual implemented or generated symbols during link.
- **Integration role**: Makes COM loader/registration entry points visible in expected Windows-style DLL ABI.
- **Risks**:
  - Potential symbol mismatch: `DllCanUnloadNow` is declared here but not shown in provided C source.
  - Calling convention/signature drift would break COM host interactions.
- **Study notes**: Check final built exports (`objdump`/`winedump`) and where `DllCanUnloadNow` resolves from in this module.

