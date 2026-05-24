# Research: sources/multimedia/ffmpeg/libavutil/hwcontext_videotoolbox.h

Source group: `group-023586-86f4374487d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_vaapi.c`
- **Purpose:** Full VAAPI backend for FFmpeg `AVHWDeviceContext`/`AVHWFramesContext`: device discovery/init, surface pool management, CPU mapping, and DRM PRIME interop.
- **Important symbols/config:** `VAAPIDeviceContext`, `VAAPIFramesContext`, `VAAPIMapping`; `vaapi_format_map` (VA fourcc <-> `AVPixelFormat` + UV swap); driver quirks (`AV_VAAPI_DRIVER_QUIRK_*`); compile gates `HAVE_VAAPI_DRM/X11/WIN32`, `CONFIG_LIBDRM`, `VA_CHECK_VERSION(...)`.
- **Dependencies:** libva core (`vaInitialize`, surface/image APIs), optional libdrm + DRM fourcc/modifiers, X11, Win32 DXGI path, FFmpeg hwcontext internals (`ff_hwframe_map_create`, pools, constraints).
- **Integration role:** Registers `ff_hwcontext_type_vaapi` with callbacks for device create/derive/init, frames init/get buffer, transfer/map to memory and DRM PRIME, and format negotiation.
- **Risks:** Heavy platform/version branching; driver quirk matching via vendor string can drift; direct mapping may be functionally correct but slow for reads; careful fd/lifetime ownership needed in PRIME export/import paths; chroma plane swap handling is format-sensitive.
- **Study notes:** Focus on flow: `vaapi_device_create` -> `vaapi_device_init` -> `vaapi_frames_init` -> map/transfer functions. Pay extra attention to PRIME_2 fallback logic and `derive_works` behavior.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_vaapi.h`
- **Purpose:** Public VAAPI hwcontext API contract used by callers and by `hwcontext_vaapi.c`.
- **Important symbols/config:** quirk bitmask enum; `AVVAAPIDeviceContext` (`display`, `driver_quirks`); `AVVAAPIFramesContext` (surface attributes + pooled `VASurfaceID`s); `AVVAAPIHWConfig` (`VAConfigID`).
- **Dependencies:** libva types (`VADisplay`, `VASurfaceAttrib`, `VAConfigID`), FFmpeg hwdevice/hwframes abstractions.
- **Integration role:** Defines user-visible knobs and shared structs backing device/frame contexts.
- **Risks:** Mis-setting quirks can force wrong behavior; fixed-size pool requirement for render-target usage is easy to miss.
- **Study notes:** Read this first to understand which fields are user-supplied vs filled during init.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_vdpau.c`
- **Purpose:** VDPAU backend for device/frame setup and CPU transfer to/from `VdpVideoSurface`.
- **Important symbols/config:** per-chroma format maps (`vdpau_pix_fmts` + `VDPAUPixFmtMap` tables), callback loading via `GET_CALLBACK`, `VDPAUDeviceContext` function pointers, X11 device creation (`HAVE_VDPAU_X11`).
- **Dependencies:** VDPAU API (`vdpau.h`, optional `vdpau_x11.h`), X11, FFmpeg buffer pools/hwcontext helpers.
- **Integration role:** Registers `ff_hwcontext_type_vdpau`; negotiates supported software formats by querying transfer capability; allocates/destroys VDPAU surfaces; performs upload/download with format-specific plane handling.
- **Risks:** Capability-driven format lists can vary across drivers; strict `uint32_t` linesize conversion checks can reject unusual frames; chroma-plane swap for YV12/444 formats must match exactly; fewer interop paths than VAAPI.
- **Study notes:** Main path is callback resolution -> `vdpau_init_pixmfts` -> frame pool alloc -> transfer funcs. Watch how `frames_sw_format` maps to chroma type.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_vdpau.h`
- **Purpose:** Public VDPAU hwcontext header.
- **Important symbols/config:** `AVVDPAUDeviceContext` with `VdpDevice` and `VdpGetProcAddress`.
- **Dependencies:** VDPAU headers/types.
- **Integration role:** Minimal public device context consumed by backend init; no dedicated public frames struct currently.
- **Risks:** Very thin API means most behavior is implicit in `.c`; callers must provide valid device/proc resolver.
- **Study notes:** Treat as ABI surface only; implementation details live in `hwcontext_vdpau.c`.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_videotoolbox.c`
- **Purpose:** VideoToolbox/CoreVideo frames backend: CVPixelBuffer pool allocation, frame mapping, CPU transfer, and metadata attachment propagation.
- **Important symbols/config:** `VTFramesContext` (`AVVTFramesContext` + `CVPixelBufferPoolRef`), `cv_pix_fmts` mapping table (with full-range flags), `supported_formats`, attachment helpers (`vt_pixbuf_set_*`), availability-gated APIs/macros.
- **Dependencies:** VideoToolbox/CoreVideo/CoreFoundation/Color APIs, FFmpeg hwcontext + frame metadata enums.
- **Integration role:** Registers `ff_hwcontext_type_videotoolbox`; supports frame allocation, map-from (hardware -> software view), transfer to/from CPU memory, and color/aspect/chroma metadata synchronization onto CVPixelBuffer attachments.
- **Risks:** Platform availability fragmentation (compile-time and runtime checks); strict format/dimension matching in map path; attachment mapping may drop unsupported metadata and only logs warnings; device selection unsupported.
- **Study notes:** Key behavior is in mapping table + attachment propagation; follow `vt_transfer_data_to` to see where metadata gets written after pixel copy.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_videotoolbox.h`
- **Purpose:** Public VideoToolbox hwcontext API and utility mapping/attachment functions.
- **Important symbols/config:** `AVVTFramesContext.color_range`; exported mapping helpers (`av_map_videotoolbox_format_*`, chroma/color mapping); `av_vt_pixbuf_set_attachments`.
- **Dependencies:** VideoToolbox/CoreFoundation types, FFmpeg `AVFrame` color/chroma enums.
- **Integration role:** Gives callers stable helpers for AV<->CoreVideo pixel format and metadata translation, aligned with backend behavior.
- **Risks:** Helpers can return `0`/`NULL` for unsupported mappings, so callers must handle fallback/unset semantics.
- **Study notes:** Use this header as reference for externally supported metadata/pixfmt conversions before diving into backend internals.

