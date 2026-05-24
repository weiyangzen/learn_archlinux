# Research: sources/gaming/wine/dlls/msmpeg2vdec/msmpeg2vdec.spec

Source group: `group-019116-957c6228a6ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msmpeg2vdec/Makefile.in`
- **Purpose:** Build definition for `msmpeg2vdec.dll` in Wine.
- **Important symbols/configuration:**  
  - `MODULE = msmpeg2vdec.dll` sets output binary.  
  - `PARENTSRC = ../wmvdecod` indicates shared/parent source layout with `wmvdecod`.  
  - `SOURCES` includes `msmpeg2vdec.c`, `msmpeg2vdec.idl`, `video_decoder.c`.
- **Dependencies:** Imports COM/Media Foundation related libs: `combase`, `mfplat`, `mfuuid`, plus GUID/interface libs (`dmoguids`, `strmiids`, `wmcodecdspuuid`, `uuid`).
- **Integration role:** Connects COM class/registration entrypoints (`msmpeg2vdec.c`) with decoder implementation (`video_decoder.c`) and type library/registration metadata (`.idl`).
- **Risks:** Build-time/link-time fragility if imported GUID libs or Media Foundation symbols diverge from expected Wine/Windows behavior.
- **Study notes:** Start here to map module boundaries and shared code ancestry before deep-diving decoder logic.

### FILE: `sources/gaming/wine/dlls/msmpeg2vdec/msmpeg2vdec.c`
- **Purpose:** Implements DLL COM class factory routing and Media Foundation Transform (MFT) registration lifecycle.
- **Important symbols/configuration:**  
  - `DllGetClassObject`: only recognizes `CLSID_MSH264DecoderMFT`; delegates to `h264_decoder_factory`.  
  - `DllRegisterServer`: registers resources and MFT with input types `H264`/`H264_ES` and output types `NV12`, `YV12`, `IYUV`, `I420`, `YUY2`.  
  - `DllUnregisterServer`: unregisters resources and MFT.  
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(dmo)`.
- **Dependencies:** `video_decoder.h` (factory + CLSID context), `rpcproxy.h` (`__wine_register_resources`/unregister), MF APIs (`MFTRegister`, `MFTUnregister`), GUID helpers.
- **Integration role:** This is the activation/registration surface that makes the H.264 decoder discoverable through COM + Media Foundation enumeration.
- **Risks:**  
  - Narrow CLSID support returns `CLASS_E_CLASSNOTAVAILABLE` for unknown classes (intentional but strict).  
  - Registration failure short-circuits; partial registration states depend on caller/install flow.  
  - Output subtype list may not cover all app expectations.
- **Study notes:** Cross-reference `h264_decoder_factory` and CLSID definitions in `video_decoder.*` to confirm runtime object creation path.

### FILE: `sources/gaming/wine/dlls/msmpeg2vdec/msmpeg2vdec.idl`
- **Purpose:** Declares COM coclass metadata for the H.264 decoder MFT.
- **Important symbols/configuration:**  
  - `uuid(62ce7e72-4c71-4d20-b15d-452831a87d9d)` for `CMSH264DecoderMFT`.  
  - `threading(both)` declares apartment compatibility.  
  - `#pragma makedep register` ties into Wine registration generation flow.
- **Dependencies:** Consumed by Wine IDL/build tooling; aligns with CLSID used by `DllGetClassObject`/`MFTRegister`.
- **Integration role:** Provides registry/type metadata so COM activation and registration scripts can bind this coclass.
- **Risks:** UUID/threading mismatch with implementation would cause activation/runtime inconsistencies.
- **Study notes:** Verify CLSID consistency across IDL-generated headers, `video_decoder` declarations, and registration calls.

### FILE: `sources/gaming/wine/dlls/msmpeg2vdec/msmpeg2vdec.spec`
- **Purpose:** Export table for the DLL, including public-name compatibility stubs and private COM entrypoints.
- **Important symbols/configuration:**  
  - Multiple architecture-specific C++-mangled `GetSurface*`/`LoadSurface` stubs.  
  - `GetH264DecoderFunctionTable` is stubbed.  
  - `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` exported as `-private stdcall`.
- **Dependencies:** Wine loader/export resolution; consumers that probe legacy/proprietary exports.
- **Integration role:** Ensures binary-level interface presence even where implementation is not complete, while exposing required COM server hooks.
- **Risks:** Stubbed exports can satisfy symbol lookup but fail functional callers at runtime; architecture-specific mangled names must stay exact.
- **Study notes:** If app compatibility issues arise, check which stubbed export is actually invoked and whether a real implementation is needed.

