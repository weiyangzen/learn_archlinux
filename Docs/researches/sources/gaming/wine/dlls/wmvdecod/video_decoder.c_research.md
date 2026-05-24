# Research: sources/gaming/wine/dlls/wmvdecod/video_decoder.c

Source group: `group-019829-67b4ad8f99cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wmvdecod/Makefile.in`
- Purpose: Defines the `wmvdecod.dll` build unit and its source composition.
- Important configuration: `MODULE = wmvdecod.dll`; `SOURCES` are `video_decoder.c`, `wmvdecod.c`, `wmvdecod.idl`.
- Dependencies: Links against COM/media stacks via `IMPORTS` (`combase`, `mfplat`, `msdmo`, `wmcodecdspuuid`, `strmiids`, `dmoguids`, etc.).
- Integration role: Connects this DLL into Wine’s media pipeline with both Media Foundation and DMO-facing dependencies.
- Risks: Missing/incorrect import libs would fail linking or runtime registration paths.
- Study notes: Import list hints dual compatibility targets (MFT + legacy DMO), not just one decoder API.

## `sources/gaming/wine/dlls/wmvdecod/video_decoder.c`
- Purpose: Implements class-factory objects that forward decoder instantiation to internal “wg” decoder CLSIDs.
- Important symbols:
  - `MEDIASUBTYPE_VC1S`, `MEDIASUBTYPE_WMV_Unknown` GUID definitions.
  - `h264_decoder_factory_CreateInstance()` -> `CLSID_wg_h264_decoder`.
  - `wmv_decoder_factory_CreateInstance()` -> `CLSID_wg_wmv_decoder`.
  - Exported factory instances: `h264_decoder_factory`, `wmv_decoder_factory`.
- Dependencies: COM activation (`CoCreateInstance`, `CLSCTX_INPROC_SERVER`), shared class-factory helpers from `video_decoder.h`.
- Integration role: Acts as thin adapter layer; this DLL does not implement decode logic itself here, it delegates to other in-proc components.
- Risks:
  - Hardcoded CLSIDs create strict runtime coupling to corresponding internal decoder COM servers.
  - `h264_decoder_factory` is defined but not used in shown `DllGetClassObject` path, suggesting partial/future wiring.
- Study notes: This file is mostly factory plumbing plus media subtype GUID ownership.

## `sources/gaming/wine/dlls/wmvdecod/video_decoder.h`
- Purpose: Shared header for factory declarations and common `IClassFactory` helper methods.
- Important symbols:
  - `extern IClassFactory h264_decoder_factory;`
  - `extern IClassFactory wmv_decoder_factory;`
  - Inline helpers: `class_factory_QueryInterface/AddRef/Release/LockServer`.
- Dependencies: Windows COM/media headers (`dshow.h`, `mfidl.h`, `wmcodecdsp.h`, `d3d9.h`).
- Integration role: Centralizes minimal class-factory behavior reused by per-codec factories.
- Risks:
  - `AddRef`/`Release` return constants (non-refcounted lifetime model); valid for static singleton factories, but unsafe if reused for heap objects.
  - `LockServer` no-op may be insufficient if unload semantics ever become strict.
- Study notes: Design assumes static factory singletons with process-lifetime behavior.

## `sources/gaming/wine/dlls/wmvdecod/wmvdecod.c`
- Purpose: DLL entrypoints for COM class resolution and registration/unregistration of WMV decoder as both MFT and DMO.
- Important symbols/configuration:
  - `DllGetClassObject()` supports `CLSID_WMVDecoderMFT` only.
  - `DllRegisterServer()` calls:
    - `__wine_register_resources()`
    - `MFTRegister(...)` with WMV/VC1 input types and YUV/RGB outputs
    - `DMORegister(...)` with parallel DMO media type tables.
  - `DllUnregisterServer()` reverses via `__wine_unregister_resources`, `MFTUnregister`, `DMOUnregister`.
  - Defines DMO RGB subtype GUIDs mapped from `D3DFMT_*`.
- Dependencies: Wine resource registration, Media Foundation (`MFTRegister`), DirectShow/DMO (`DMORegister`), codec/media GUID sets.
- Integration role: Main bridge exposing the decoder into Windows multimedia enumeration paths so applications can discover/use it.
- Risks:
  - Registration/unregistration is stepwise and returns on first failure; partial registration states are possible.
  - Input/output subtype coverage is fixed tables; unsupported subtype combinations may fail negotiation.
  - Unknown CLSID requests only log `FIXME`, which may hide missing class exposure during integration.
- Study notes: Strong signal that Wine wants compatibility with both newer MF transforms and legacy DMO consumers.

## `sources/gaming/wine/dlls/wmvdecod/wmvdecod.idl`
- Purpose: Declares COM coclass metadata for registration/build tooling.
- Important symbols/configuration:
  - `#pragma makedep register` indicates registration metadata generation in build.
  - Coclass `CWMVDecMediaObject` with UUID `82d353df-90bd-4382-8bc2-3f6192b76e34`, `threading(both)`.
- Dependencies: MIDL/IDL toolchain and Wine registration generation flow.
- Integration role: Provides typelib/registry-facing class identity used by COM registration paths.
- Risks: UUID/threading mismatch with runtime class behavior would cause activation/runtime model issues.
- Study notes: Minimal IDL; implementation behavior is mostly in C registration and class factory logic.

## `sources/gaming/wine/dlls/wmvdecod/wmvdecod.spec`
- Purpose: Declares exported DLL entrypoints for Wine loader.
- Important symbols:
  - `DllCanUnloadNow`
  - `DllGetClassObject`
  - `DllRegisterServer`
  - `DllUnregisterServer`
  - All marked `-private`.
- Dependencies: Wine spec/export mechanism.
- Integration role: Ensures COM and registration APIs are visible with stdcall signatures while remaining private to expected consumers.
- Risks: Export signature drift versus implementation would break COM activation/registration.
- Study notes: Classic COM server export surface; no extra public APIs beyond lifecycle/registration hooks.

