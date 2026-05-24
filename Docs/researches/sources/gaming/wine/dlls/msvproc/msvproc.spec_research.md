# Research: sources/gaming/wine/dlls/msvproc/msvproc.spec

Source group: `group-019194-e52000e872b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvproc/Makefile.in`
- **Purpose**: Defines Wine build metadata for `msvproc.dll`, a Media Foundation video processor-related DLL.
- **Important configuration**
  - `MODULE = msvproc.dll`
  - `SOURCES = msvproc.c msvproc.idl`
  - `IMPORTS` includes COM/MF and media GUID libraries: `combase`, `mfplat`, `mfuuid`, plus GUID containers (`dmoguids`, `dxguid`, `strmiids`, `wmcodecdspuuid`, `uuid`).
- **Dependencies**: Strongly tied to COM activation and Media Foundation registration/runtime types.
- **Integration role**: Build glue that links the C implementation and IDL-generated registration metadata into a COM-visible DLL.
- **Risks**
  - Import list correctness is critical; missing GUID libs would break registration/activation paths at runtime.
- **Study notes**
  - This file confirms the module is mostly a registration/activation shim rather than a full processing implementation.

### `sources/gaming/wine/dlls/msvproc/msvproc.c`
- **Purpose**: Implements COM class factory exposure and Media Foundation Transform (MFT) register/unregister lifecycle for `VideoProcessorMFT`.
- **Important symbols/configuration**
  - `DllGetClassObject`: returns class factory only for `CLSID_VideoProcessorMFT`.
  - `video_processor_factory_CreateInstance`: delegates to `CoCreateInstance()` of a hardcoded internal CLSID `d527607f-89cb-4e94-9571-bcfe62175613` (`CLSID_wg_video_processor`).
  - Minimal class factory methods (`QueryInterface`, constant `AddRef`/`Release`, `LockServer` no-op success).
  - `DllRegisterServer` / `DllUnregisterServer`: calls `__wine_register_resources()`/`__wine_unregister_resources()` and `MFTRegister`/`MFTUnregister`.
  - Media subtype GUID setup: defines `MFVideoFormat_ABGR32` and `MFVideoFormat_P208`.
  - MFT registration name: `"Microsoft Video Processor MFT"`, category `MFT_CATEGORY_VIDEO_PROCESSOR`, flag `MFT_ENUM_FLAG_SYNCMFT`.
  - Input/output format lists are broad and mostly symmetric; input includes `MFVideoFormat_420O`, output does not.
- **Dependencies**
  - COM and MF APIs (`CoCreateInstance`, `MFTRegister`, `MFTUnregister`).
  - Wine resource registration helpers.
  - CLSID/type constants from MF/D3D/GUID headers.
- **Integration role**
  - Acts as compatibility/bridge DLL: exposes expected Microsoft class identity while redirecting instantiation to Wine’s internal video processor implementation.
  - Registers discoverable transform capabilities for MF enumeration.
- **Risks**
  - Hardcoded internal CLSID coupling: if target class is missing/unregistered, activation fails despite class factory presence.
  - Fixed/non-refcounted factory (`AddRef` returns 2, `Release` returns 1) is typical static-factory style, but nonstandard behavior can confuse assumptions in callers/tests.
  - Input/output format mismatch (`420O` only in input) may produce negotiation edge cases.
  - `FIXME` path for unknown CLSID indicates partial class surface.
- **Study notes**
  - Key behavior is indirection: `CLSID_VideoProcessorMFT` externally, internal WG processor actually instantiated.
  - Registration arrays are the main declared capability contract; compare these lists against actual processing support when debugging format negotiation issues.

### `sources/gaming/wine/dlls/msvproc/msvproc.idl`
- **Purpose**: Declares COM coclass metadata for `VideoProcessorMFT`.
- **Important symbols/configuration**
  - `#pragma makedep register`: ensures registration artifacts are generated/considered in build.
  - `coclass VideoProcessorMFT` with UUID `88753b26-5b24-49bd-b2e7-0c445c78c982`.
  - `threading(both)` declares apartment compatibility for COM registration metadata.
- **Dependencies**
  - Consumed by Wine IDL/build tooling; ties to runtime `CLSID_VideoProcessorMFT` usage in C code.
- **Integration role**
  - Provides canonical COM identity and threading model data used during resource/registry registration.
- **Risks**
  - UUID/threading metadata must stay aligned with runtime expectations and class factory behavior.
- **Study notes**
  - Empty coclass body indicates behavior is entirely in C implementation; IDL is for identity/registration, not interface contract definition here.

### `sources/gaming/wine/dlls/msvproc/msvproc.spec`
- **Purpose**: Export table definition for the DLL.
- **Important symbols/configuration**
  - Exports (private): `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies**
  - Wine loader/export mechanism; COM registration/activation tooling expects these entry points.
- **Integration role**
  - Makes the DLL consumable as a COM in-proc server and self-registering component.
- **Risks**
  - `DllCanUnloadNow` is exported here but not shown in provided C source snippet; implementation likely elsewhere or auto-provided. Mismatch would be a link/build/runtime issue.
- **Study notes**
  - `-private` suggests internal/system-oriented exports rather than user API surface; this aligns with COM server plumbing role.

