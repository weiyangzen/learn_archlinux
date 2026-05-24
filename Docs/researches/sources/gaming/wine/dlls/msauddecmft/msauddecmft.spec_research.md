# Research: sources/gaming/wine/dlls/msauddecmft/msauddecmft.spec

Source group: `group-019054-66ff20fd2065`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msauddecmft/Makefile.in`
- **Purpose:** Build definition for `msauddecmft.dll`, a Media Foundation AAC decoder transform DLL in Wine.
- **Important symbols/configuration:**  
  - `MODULE = msauddecmft.dll` sets output binary name.  
  - `IMPORTS = combase mfplat mfuuid dmoguids strmiids wmcodecdspuuid uuid` links COM/MF and GUID-bearing libs.  
  - `SOURCES` includes C implementation and IDL metadata.
- **Dependencies:** Strongly tied to COM (`combase`) and Media Foundation platform (`mfplat`, `mfuuid`), with GUID libraries for CLSIDs/IIDs.
- **Integration role:** Connects source + registration metadata into a loadable COM/MFT DLL discoverable by MF enumeration.
- **Risks:** Import list can drift from real usage (unused/implicit GUID dependencies), causing fragile link behavior when symbols move.
- **Study notes:** In Wine, `Makefile.in` + `IDL` typically drive both code build and registry/resource generation for COM classes.

## `sources/gaming/wine/dlls/msauddecmft/msauddecmft.c`
- **Purpose:** Minimal COM class-factory shim that exposes `CLSID_MSAACDecMFT` and registers/unregisters it as an audio decoder MFT.
- **Important symbols/configuration:**  
  - `DEFINE_MEDIATYPE_GUID(MFAudioFormat_RAW_AAC, WAVE_FORMAT_RAW_AAC1)` defines missing/needed media subtype GUID.  
  - `DllGetClassObject()` returns factory only for `CLSID_MSAACDecMFT`.  
  - `aac_decoder_factory_CreateInstance()` forwards to internal decoder CLSID `{e7889a8a-2083-4844-8370-5ee349b14503}` via `CoCreateInstance`.  
  - `DllRegisterServer()` calls `__wine_register_resources()` then `MFTRegister(...)` with input types AAC/RAW_AAC/ADTS and outputs Float/PCM, flagged `MFT_ENUM_FLAG_SYNCMFT`.  
  - `DllUnregisterServer()` unregisters resources and `MFTUnregister(CLSID_MSAACDecMFT)`.
- **Dependencies:** COM activation (`CoCreateInstance`), MF transform registration APIs (`MFTRegister/MFTUnregister`), Wine resource registration helpers, MF type GUIDs.
- **Integration role:** Adapter layer making Wine’s internal AAC decoder appear as Microsoft AAC decoder MFT to MF clients.
- **Risks:**  
  - Hard-coded internal CLSID coupling: if backend decoder class changes, activation breaks.  
  - Factory `AddRef/Release` are stubbed constants (singleton style); usually fine but nonstandard lifetime semantics.  
  - No local `DllCanUnloadNow` here; export exists in `.spec`, so behavior depends on external/shared implementation conventions.
- **Study notes:** This file is mostly registration/glue, not decoding logic; actual decode implementation likely lives behind the internal CLSID component.

## `sources/gaming/wine/dlls/msauddecmft/msauddecmft.idl`
- **Purpose:** Declares the COM coclass identity for AAC decoder MFT.
- **Important symbols/configuration:**  
  - `uuid(32d186a7-218f-4c75-8876-dd77273a8999)` corresponds to `CLSID_MSAACDecMFT`.  
  - `threading(both)` declares apartment compatibility.  
  - `#pragma makedep register` instructs Wine build tooling to generate registration dependencies/artifacts.
- **Dependencies:** MIDL/IDL toolchain and Wine registration generation path.
- **Integration role:** Source of truth for CLSID and COM registration metadata consumed during DLL registration.
- **Risks:** UUID/threading mismatch with runtime behavior would cause activation or threading-model inconsistencies.
- **Study notes:** Empty coclass body is expected for class identity-only COM server definitions.

## `sources/gaming/wine/dlls/msauddecmft/msauddecmft.spec`
- **Purpose:** Defines exported stdcall entry points for the DLL.
- **Important symbols/configuration:** Exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` as `-private`.
- **Dependencies:** Wine loader/export system; COM expects these standard DLL entry points.
- **Integration role:** Makes the module discoverable/usable as COM server and self-registering component.
- **Risks:** Exporting `DllCanUnloadNow` without visible implementation in provided C file implies reliance on shared/default implementation; verify link-time resolution.
- **Study notes:** `-private` indicates internal/private export visibility semantics in Wine, while still enabling COM infrastructure usage.

