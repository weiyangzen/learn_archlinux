# Research: sources/gaming/wine/dlls/dsdmo/Makefile.in

Source group: `group-018786-2b31472a38e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dsdmo/Makefile.in`
- **Purpose**: Build definition for Wine’s `dsdmo.dll` (DirectSound DMO COM server).
- **Important configuration**
  - `MODULE = dsdmo.dll`
  - `IMPORTS = dmoguids strmiids uuid` (links GUID/type libraries needed for DMO/DirectShow COM identifiers)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when present)
  - `VER_PRODUCTVERSION = 5,3,2600,5512` (XP-era version stamp)
  - `SOURCES = dsdmo.idl main.c`
- **Dependencies**: Wine build system (`widl`, `winebuild`), COM GUID import libs.
- **Integration role**: Connects IDL registration metadata + C implementation into a loadable COM effect DLL.
- **Risks**
  - `--prefer-native` can hide Wine implementation bugs during runtime by delegating to native DLL.
  - Version pinning may affect app compatibility checks.
- **Study notes**
  - Verify how `widl` outputs registry/proxy artifacts from `dsdmo.idl`.
  - Compare with other Wine DMO DLL makefiles for consistent flags.

---

### `sources/gaming/wine/dlls/dsdmo/dsdmo.idl`
- **Purpose**: Declares COM coclasses and registration metadata for DirectSound DMO effects.
- **Important symbols/config**
  - `#pragma makedep register` indicates registration data generation.
  - Defines coclasses with `threading(both)`, `progid`, `vi_progid`, and CLSIDs:
    - `DirectSoundI3DL2ReverbDMO`
    - `DirectSoundParamEqDMO`
    - `DirectSoundWavesReverbDMO`
    - `DirectSoundEchoDMO`
    - `DirectSoundCompressorDMO`
    - `DirectSoundChorusDMO`
    - `DirectSoundFlangerDMO`
    - `DirectSoundDistortionDMO`
    - `DirectSoundGargleDMO`
- **Dependencies**: COM registration pipeline; GUID alignment with runtime class factory table in `main.c`.
- **Integration role**: Supplies CLSID/ProgID identity that clients instantiate via COM.
- **Risks**
  - CLSID/ProgID mismatch with `main.c` class factory entries would break activation.
  - No interface contracts declared here; behavior depends entirely on C-side implementations.
- **Study notes**
  - Cross-check each IDL CLSID against corresponding `GUID_DSFX_*` mapping in code.
  - Inspect generated `.rgs`/registration outputs for correctness.

---

### `sources/gaming/wine/dlls/dsdmo/dsdmo.spec`
- **Purpose**: Export table for DLL entrypoints.
- **Important symbols**
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
  - All marked `-private` (internal Wine export visibility semantics).
- **Dependencies**: Requires corresponding implementations or generated stubs at link time.
- **Integration role**: Defines COM server ABI surface expected by loader/COM runtime.
- **Risks**
  - If any exported function is missing in compiled objects/generated code, build/link fails.
  - Registration/unregistration behavior depends on generated registration artifacts from IDL.
- **Study notes**
  - Confirm where `DllRegisterServer`/`DllUnregisterServer`/`DllCanUnloadNow` are provided in this module build outputs.

---

### `sources/gaming/wine/dlls/dsdmo/main.c`
- **Purpose**: Core COM implementation of DirectSound DMO effect objects and class factories.
- **Important symbols/configuration**
  - Base object: `struct effect` with interfaces:
    - `IMediaObject`, `IMediaObjectInPlace`, `IMediaParams`, `IMediaParamInfo`, plus inner `IUnknown`.
  - Aggregation-aware COM pattern:
    - `outer_unk`, `IUnknown_inner`, delegated `QueryInterface/AddRef/Release`.
  - Thread safety:
    - `CRITICAL_SECTION cs` protects `WAVEFORMATEX format` and effect parameter structs.
  - Pluggable behavior:
    - `struct effect_ops { query_interface, destroy }`.
  - Implemented effect constructors and per-effect interface exposure:
    - `eq_create`, `reverb_create`, `waves_reverb_create`, `echo_create`, `compressor_create`, `chorus_create`, `flanger_create`, `distortion_create`, `gargle_create`.
  - Class activation:
    - `class_factories[]` maps `GUID_DSFX_*` CLSIDs to constructors.
    - `DllGetClassObject()` returns matching `IClassFactory`.
- **Behavioral status**
  - **Mostly skeleton/stubbed**: many `IMediaObject`, `IMediaObjectInPlace`, `IMediaParams`, `IMediaParamInfo` methods return `E_NOTIMPL`.
  - **Partially functional**:
    - Media type validation in `effect_SetInputType`/`effect_SetOutputType` (PCM/float, channel count limits, format matching).
    - Parameter set/get implemented for:
      - `IDirectSoundFXParamEq`
      - `IDirectSoundFXI3DL2Reverb` (except preset/quality helpers).
    - Most other effect-specific `SetAllParameters/GetAllParameters` are stubs.
- **Dependencies**
  - Headers/interfaces: `dmo.h`, `strmif.h`, `medparam.h`, `dsound.h`, COM/RPC headers.
  - GUID/constants: `uuids.h`, `dmoguids`/`strmiids` imports at link stage.
  - Wine debug/log macros.
- **Integration role**
  - Acts as COM server backend for DirectSound effect instantiation.
  - Provides enough surface for some apps that only query/create and set basic parameters.
- **Risks**
  - High compatibility risk: unimplemented processing (`ProcessInput/ProcessOutput`, inplace process) means no actual DSP path.
  - Parameter APIs for many effects return `E_NOTIMPL`; apps expecting mutable FX state may fail.
  - `SetOutputType` compares only `sizeof(WAVEFORMATEX)` via `memcmp`; extended format data (`cbSize` payload) is not validated.
  - `class_factory_AddRef/Release` are fixed values (non-refcounted singleton style); standard in Wine but worth noting in lifecycle analysis.
- **Study notes**
  - Prioritize implementing audio processing and stream/type negotiation methods for real functionality.
  - Audit each `IDirectSoundFX*` interface against Windows behavior tests.
  - Add tests for aggregation, media type acceptance/rejection matrix, and CLSID activation coverage.

