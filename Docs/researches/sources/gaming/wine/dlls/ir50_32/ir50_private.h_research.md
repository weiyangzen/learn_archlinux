# Research: sources/gaming/wine/dlls/ir50_32/ir50_private.h

Source group: `group-018924-20e5ef0a6653`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ir50_32/Makefile.in`
- **Purpose**: Declares Wine build metadata for the `ir50_32.dll` module (Indeo 5 decoder shim).
- **Important configuration**
  - `MODULE = ir50_32.dll`
  - `IMPORTS = winegstreamer user32 mfplat mfuuid`
  - `SOURCES = ir50.c ir50_32.rc`
- **Dependencies**
  - `winegstreamer`: actual decoder backend creation.
  - `mfplat`/`mfuuid`: Media Foundation types/UUIDs.
  - `user32`: likely indirect/runtime linkage expectations for VFW-style codec DLL environment.
- **Integration role**: Wires this codec DLL into Wine’s DLL build; ensures the C implementation plus resources are linked with required Media Foundation/GStreamer bridge.
- **Risks**
  - Tight coupling to `winegstreamer` availability; missing backend likely means codec open/decode fails.
  - Import list suggests runtime behavior depends on MF stack being functional in target Wine build.
- **Study notes**
  - This file confirms architecture: thin VFW-facing DLL delegating decode to MF/GStreamer path.

## `sources/gaming/wine/dlls/ir50_32/ir50.c`
- **Purpose**: Implements VFW driver entrypoints for Intel Indeo 5 (`IV50`) decode and maps them to an `IMFTransform` decoder instance.
- **Important symbols / flow**
  - `IV50_MAGIC` and `MFVideoFormat_IV50`: codec identity in VFW + MF.
  - `IV50_Open()`: validates `ICTYPE_VIDEO`, calls `winegstreamer_create_video_decoder()`, returns decoder pointer as driver ID.
  - `decompress_query()`: validates src/dst format compatibility (IV50 input; RGB24/32/16 or RGB565 bitfields output; matching geometry).
  - `IV50_DecompressGetFormat()`: returns default output format (BI_RGB, 24bpp) or size requirement.
  - `decompress_begin()`: configures MFT input/output media types (`MF_MT_FRAME_SIZE`, subtype, stride).
  - `decompress()`: allocates MF samples/buffers, copies compressed input, runs `ProcessInput/ProcessOutput`, copies decoded image via `MFCopyImage`.
  - `IV50_DriverProc()`: central message dispatcher (`DRV_*`, `ICM_*`), includes legacy `ICM_DECOMPRESS*` and extended `ICM_DECOMPRESSEX*`.
  - `DllMain()`: stores module handle and disables thread callbacks.
- **Dependencies**
  - Win32/VFW headers (`vfw.h`, driver message constants, `ICDECOMPRESS*` structs).
  - Media Foundation COM APIs (`IMFTransform`, `IMFMediaType`, `IMFSample`, `IMFMediaBuffer`).
  - External decoder factory: `winegstreamer_create_video_decoder()`.
- **Integration role**
  - Acts as a compatibility bridge for apps expecting the legacy VFW `ir50_32` codec while internally using Wine’s MF/GStreamer decoding pipeline.
- **Risks / edge cases**
  - **Stride calculation appears suspicious**: `stride = (out->bmiHeader.biWidth + 3) & ~3;` ignores bytes-per-pixel when setting `MF_MT_DEFAULT_STRIDE`; could misconfigure non-8bpp outputs.
  - Buffer sizing trusts `biSizeImage`; malformed headers could cause decode/copy issues if upstream validation is weak.
  - Limited format support (no scaling/cropping; strict source rect checks); some apps may request unsupported transforms.
  - `ProcessOutput` stream-change handling retries once only; complex MFT renegotiation paths are not handled.
  - No compression implementation (`ICM_COMPRESS*` mostly stubbed/`FIXME`).
- **Study notes**
  - Message mapping in `IV50_DriverProc()` is the key to understanding behavior parity with native VFW codecs.
  - Decode path is stateless per call except MFT type setup during `*_BEGIN`; lifecycle is tied to `DRV_OPEN`/`DRV_CLOSE`.

## `sources/gaming/wine/dlls/ir50_32/ir50_32.rc`
- **Purpose**: Resource script providing localized strings for codec identity.
- **Important symbols/config**
  - Includes `ir50_private.h` for `IDS_NAME`/`IDS_DESCRIPTION`.
  - Defines English stringtable:
    - `IDS_NAME`: `"Indeo5"`
    - `IDS_DESCRIPTION`: `"Indeo Video Interactive version 5 video codec"`
- **Dependencies**
  - Resource IDs consumed by `LoadStringW()` in `IV50_GetInfo()`.
- **Integration role**
  - Supplies user-visible metadata for `ICM_GETINFO` responses in VFW codec enumeration/UI.
- **Risks**
  - Minimal; mostly localization/metadata correctness.
- **Study notes**
  - `#pragma makedep po` indicates translation/PO integration in Wine’s build tooling.

## `sources/gaming/wine/dlls/ir50_32/ir50_32.spec`
- **Purpose**: Exports DLL entrypoint symbol for Wine loader/ABI.
- **Important symbols/config**
  - `DriverProc` exported as private stdcall, bound to `IV50_DriverProc`.
- **Dependencies**
  - Must stay aligned with function signature in `ir50.c`.
- **Integration role**
  - Enables VFW driver message dispatch into this module.
- **Risks**
  - Signature/export mismatch would break codec load or message handling.
- **Study notes**
  - Single-export DLL reinforces that all functionality is routed through classic `DriverProc`.

## `sources/gaming/wine/dlls/ir50_32/ir50_private.h`
- **Purpose**: Internal shared declarations for the module.
- **Important symbols/config**
  - Defines `COBJMACROS` for COM-style macro calls.
  - Includes MF API headers (`mfapi.h`, `mfidl.h`, `mftransform.h`, etc.).
  - Resource IDs: `IDS_NAME`, `IDS_DESCRIPTION`.
  - Declares `winegstreamer_create_video_decoder(IMFTransform **out)`.
- **Dependencies**
  - Media Foundation interfaces/types and Wine’s winegstreamer bridge function.
- **Integration role**
  - Centralizes private API contract between `ir50.c`, resource script, and external decoder factory.
- **Risks**
  - Contract fragility: if `winegstreamer_create_video_decoder` semantics change, runtime failures surface in `DRV_OPEN` and decode paths.
- **Study notes**
  - This header makes explicit that decode implementation is delegated, not native IV50 bitstream parsing in this DLL.

