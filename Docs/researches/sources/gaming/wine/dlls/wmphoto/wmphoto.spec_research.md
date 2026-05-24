# Research: sources/gaming/wine/dlls/wmphoto/wmphoto.spec

Source group: `group-019824-13d27fb45365`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wmphoto/Makefile.in`
- **Purpose:** Build definition for `wmphoto.dll`, Wine’s WIC JPEG-XR/WMP codec module.
- **Important config/symbols:**
  - `MODULE = wmphoto.dll`
  - `IMPORTS = $(JXR_PE_LIBS) windowscodecs uuid ole32 oleaut32 propsys rpcrt4 shlwapi`
  - `EXTRAINCL = $(JXR_PE_CFLAGS)` to pull JXR headers/flags.
  - `PARENTSRC = ../windowscodecs` indicates shared WIC infrastructure.
  - `EXTRADLLFLAGS = -Wb,--prefer-native` prefers native DLL when available.
  - `SOURCES` includes decoder, JXR bridge, COM entrypoints, IDL.
- **Dependencies:** jxrlib (via `JXR_PE_*`), Wine `windowscodecs` internals, COM/RPC system libs.
- **Integration role:** Wires this DLL into Wine’s codec stack as a separate module with shared code from `windowscodecs`.
- **Risks:** Build/runtime behavior depends on external JXR PE library presence and ABI compatibility.
- **Study notes:** Compare with other Wine codec Makefiles for expected encoder/decoder parity and fallback behavior.

## `sources/gaming/wine/dlls/wmphoto/jxrlib.c`
- **Purpose:** Adapter layer between Wine’s internal decoder interface and Microsoft JPEG-XR reference APIs (`PKImageDecode`, `WMPStream`).
- **Important symbols/configuration:**
  - `pixel_format_bpp[]` + `pixel_format_get_bpp()` map WIC pixel format GUIDs to bit depth.
  - `struct wmp_decoder` holds decoder state, stream bridge, cached frame buffer.
  - `wmp_stream_*` methods implement JXR stream callbacks over Wine `IStream`.
  - `wmp_decoder_initialize()` probes metadata, selects frame 0, populates `decoder_frame`.
  - `wmp_decoder_copy_pixels()` lazily decodes/caches full frame, then crops/copies via `copy_pixels(...)`.
  - `wmp_decoder_create()` registers decoder/container CLSID/GUID metadata.
- **Dependencies:** `JXRGlue.h`, Wine `wincodecs_private.h` helpers (`stream_read/write/seek`, `copy_pixels`, decoder abstractions), COM `IStream`.
- **Integration role:** Core decode engine used by class factory path in `main.c` and wrapped by common WIC decoder object creation.
- **Risks:**
  - `wmp_stream_EOS()` is stubbed (`FALSE` always).
  - Multi-frame JPEG-XR explicitly unsupported (`frame_count` forced to 1; frame>0 returns `E_NOTIMPL`).
  - In `wmp_decoder_copy_pixels()`, JXR `Copy()` is called with caller `stride` instead of internal `frame_stride`; this looks fragile/mismatched for cached full-frame decode.
  - Minimal metadata block support (`get_metadata_blocks` always empty).
- **Study notes:** Inspect `decoder.c`/`wincodecs_common.c` to confirm expected stride contract and error handling patterns.

## `sources/gaming/wine/dlls/wmphoto/main.c`
- **Purpose:** COM entrypoints and class factory for `CLSID_WICWmpDecoder`.
- **Important symbols/configuration:**
  - `wmp_class_factory_*` implements `IClassFactory`.
  - `wmp_class_factory_CreateInstance()` calls `wmp_decoder_create()` then `CommonDecoder_CreateInstance(...)`.
  - `DllGetClassObject()` only serves `CLSID_WICWmpDecoder`; others return `CLASS_E_CLASSNOTAVAILABLE`.
  - `DllMain()` stores module handle and disables thread notifications.
  - Helper utilities: `create_instance()`, `get_decoder_info()` for broader WIC interactions.
- **Dependencies:** COM (`CoCreateInstance`, class factory interfaces), Wine `wincodecs_private` common decoder wrapper.
- **Integration role:** Registration-time/runtime COM glue exposing decoder to applications through standard WIC class activation.
- **Risks:**
  - Encoder coclass exists in IDL but no class factory path here.
  - `LockServer` is stubbed.
- **Study notes:** Cross-check with registration code (likely in shared files) to see how encoder CLSID is handled or intentionally omitted.

## `sources/gaming/wine/dlls/wmphoto/wmphoto.idl`
- **Purpose:** COM type/registration declarations for WMP decoder and encoder coclasses.
- **Important symbols/configuration:**
  - `WICWmpDecoder` UUID `a26cec36-234c-4950-ae16-e34aace71d0d`, default `IWICBitmapDecoder`.
  - `WICWmpEncoder` UUID `ac4ce3cb-e1c1-44cd-8215-5a1665509ec2`, default `IWICBitmapEncoder`.
  - `threading(both)` on both coclasses.
  - `#pragma makedep register` indicates registration artifact generation.
- **Dependencies:** `unknwn.idl`, `wincodec.idl`.
- **Integration role:** Defines COM identity/contracts used by registration and activation.
- **Risks:** Declares encoder interface presence that may not be fully implemented in this DLL code path.
- **Study notes:** Verify generated headers/proxy and runtime registration align with only-decoder implementation.

## `sources/gaming/wine/dlls/wmphoto/wmphoto.spec`
- **Purpose:** Wine export table for DLL entrypoints.
- **Important symbols/configuration:**
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Implementations may be local or resolved from shared parent/source linkage.
- **Integration role:** Makes COM lifecycle and registration functions visible to Wine loader/COM infrastructure.
- **Risks:** If any listed export lacks implementation in compiled objects, link/runtime issues occur; this file alone doesn’t show provider location.
- **Study notes:** Confirm where `DllRegisterServer`/`DllUnregisterServer`/`DllCanUnloadNow` are implemented (likely shared `windowscodecs` code).

