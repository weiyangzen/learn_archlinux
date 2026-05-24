# Research: sources/gaming/wine/dlls/iyuv_32/iyuv_private.h

Source group: `group-018930-8d2499505f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/iyuv_32/Makefile.in`
- Purpose: Builds Wine’s `iyuv_32.dll` VFW codec module.
- Important configuration: `MODULE = iyuv_32.dll`; `SOURCES = iyuv.c iyuv_32.rc`; imports `user32`, `mfplat`, `ole32`, `winegstreamer`.
- Dependencies: Media Foundation platform (`mfplat`), COM runtime (`ole32`), Wine GStreamer bridge, plus user32 linkage.
- Integration role: Declares this DLL as a small codec wrapper implemented in C with resource strings.
- Risks: Import list implies runtime dependency on Wine’s MF/GStreamer path; missing/partial backend support will degrade decode behavior.

### `sources/gaming/wine/dlls/iyuv_32/iyuv.c`
- Purpose: Implements VFW `DriverProc` for an IYUV/I420 “decoder” that converts YUV frames to RGB through an `IMFTransform`.
- Important symbols/configuration:
  - `FOURCC_I420`, `FOURCC_IYUV`, `compare_fourcc` (case-insensitive FOURCC compare).
  - `winegstreamer_create_color_converter()` used in `IYUV_Open`.
  - Message handlers: `ICM_DECOMPRESS_QUERY`, `GET_FORMAT`, `BEGIN`, `DECOMPRESS`, etc.
  - Output formats accepted: only `BI_RGB` with 24/16/8 bpp.
- Dependencies:
  - Win32/VFW APIs (`vfw.h`, `DriverProc` message contract).
  - Media Foundation (`IMFTransform`, `IMFMediaType`, samples/buffers).
  - Wine GStreamer adapter for color conversion MFT creation.
- Integration role:
  - Acts as VFW codec endpoint; host opens codec (`DRV_OPEN`), configures MF types (`DECOMPRESS_BEGIN`), submits input/output buffers (`DECOMPRESS`), and closes (`DRV_CLOSE`).
  - Publishes codec metadata via string resources (`IYUV_GetInfo`).
- Risks:
  - Height-sign mismatch risk: `DECOMPRESS_GET_FORMAT` forces `abs(in->biHeight)`, but `DECOMPRESS_BEGIN` requires exact `in->biHeight == out->biHeight`; top-down input may fail later.
  - Input subtype is always set to `MFVideoFormat_I420` even when source FOURCC is `IYUV`; usually equivalent, but relies on backend interpretation.
  - No robust sanity checking of caller-provided `biSizeImage` before memcpy/allocation; malformed headers can cause bad behavior.
  - Compression path explicitly unimplemented; callers expecting encode support get `ICERR_BADFORMAT`/FIXME.
- Study notes:
  - Trace full VFW lifecycle: `DRV_OPEN -> ICM_DECOMPRESS_QUERY -> GET_FORMAT -> BEGIN -> DECOMPRESS -> END/CLOSE`.
  - Verify stride/height conventions against MF output expectations (negative stride, top-down/bottom-up handling).

### `sources/gaming/wine/dlls/iyuv_32/iyuv_32.rc`
- Purpose: Provides localizable codec display strings.
- Important symbols/configuration: `IDS_NAME` and `IDS_DESCRIPTION` string table entries; language fixed to English/default sublanguage.
- Dependencies: `iyuv_private.h` for resource ID constants.
- Integration role: `IYUV_GetInfo` loads these strings into `ICINFO` for codec enumeration/UI.
- Risks: Minimal; only metadata quality/localization coverage concerns.

### `sources/gaming/wine/dlls/iyuv_32/iyuv_32.spec`
- Purpose: Defines exported entrypoint for the DLL.
- Important symbols/configuration: Exports `DriverProc` as `-private`, mapped to `IYUV_DriverProc`.
- Dependencies: Wine spec/export mechanism and VFW driver loading conventions.
- Integration role: Makes the codec callable by driver manager (`msvfw32`-style path).
- Risks: Single-entry export means all functionality depends on correct message dispatch in `IYUV_DriverProc`.

### `sources/gaming/wine/dlls/iyuv_32/iyuv_private.h`
- Purpose: Internal shared header for this codec module.
- Important symbols/configuration:
  - Enables COM helper macros via `#define COBJMACROS`.
  - Declares `winegstreamer_create_color_converter(IMFTransform **out)`.
  - Defines resource IDs `IDS_NAME`/`IDS_DESCRIPTION`.
- Dependencies: Media Foundation headers (`mfapi.h`, `mftransform.h`) and Win32 base types.
- Integration role: Bridges codec code to Wine’s GStreamer color-converter factory and resource constants.
- Risks: Tight compile-time coupling to MF interfaces and Wine-specific converter API.

