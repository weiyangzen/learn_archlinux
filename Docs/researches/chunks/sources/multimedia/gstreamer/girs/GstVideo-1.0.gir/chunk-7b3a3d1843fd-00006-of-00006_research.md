## CHUNK Notes: `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (chunk `00006/00006`)

### Purpose
This final chunk is the dense utility/API surface of `GstVideo` introspection data: conversion helpers, color/HDR mapping, DMA-DRM format bridges, frame mapping, event/meta APIs, multiview utilities, and string/enum conversion functions. It mainly defines callable ABI contracts (signatures, ownership, deprecation/version metadata) for bindings.

### Important symbols and configuration patterns
- **Geometry/aspect/framerate utilities**
  - `gst_video_calculate_display_ratio`, `gst_video_center_rect`, `gst_video_guess_framerate`, `gst_video_is_common_aspect_ratio`.
- **Color pipeline + standards mapping**
  - ISO/H.273 mapping: `*_from_iso`, `*_to_iso` for matrix/primaries/transfer.
  - Transfer functions: `gst_video_transfer_function_encode/decode`, equivalence checks.
  - Range normalization: `gst_video_color_range_offsets`.
- **Format/caps conversion**
  - Format conversion/introspection: `gst_video_format_from_*`, `to_*`, `get_info`, `formats_raw`, `formats_any`, `make_raw_caps*`.
  - DMA-DRM bridge: `gst_video_dma_drm_*`, `gst_video_info_dma_drm_*`, `gst_video_is_dma_drm_caps`.
- **Frame/sample conversion**
  - `gst_video_convert_sample` + async variant (callback on thread-default `GMainContext`).
  - `gst_video_frame_map` / `map_id` for safe plane access abstraction.
  - Converter/scaler/dither/chroma resampler constructors (`introspectable="0"` in some constructors).
- **Event/meta ecosystem**
  - Force-key-unit and still-frame event create/parse/check functions.
  - Many `*_meta_api_get_type` and `*_meta_get_info` hooks (HDR, crop, ROI, timecode, GL texture upload, caption, codec alpha, DSC, SEI, overlay composition, etc.).
- **Introspection annotations to track**
  - Frequent `moved-to=...` (OO binding method mapping).
  - `deprecated` + replacement guidance (notably pre-1.20 chroma/transfer APIs).
  - `transfer-ownership`, `nullable`, `allow-none`, `caller-allocates`, fixed-size arrays.

### Dependencies visible in this chunk
- Core GLib/GObject/GStreamer types: `GType`, `GValue`, `GstCaps`, `GstBuffer`, `GstSample`, `GstEvent`, `GstStructure`, `GstTaskPool`, `GstMetaInfo`, `GstClockTime`.
- Video submodules represented by source refs: `video-color`, `video-format`, `video-info(-dma)`, `video-frame`, `video-event`, `video-hdr`, `video-multiview`, `video-converter`, `video-scaler`, `video-dither`, `video-chroma`, `gstvideometa`.

### Integration role
This chunk acts as the binding contract layer for advanced video negotiation and processing:
- Negotiation and caps construction/parsing (raw + DMA-DRM + multiview/HDR).
- Runtime frame/data access and conversion orchestration.
- Metadata/event transport semantics required for encoders/decoders/sinks and downstream coordination.
- Cross-version compatibility metadata for language bindings.

### Risks and gotchas
- **Ownership/lifetime errors** are likely if `transfer-ownership` and callback destroy-notify semantics are ignored.
- **Version drift**: many APIs are version-gated (`1.24+`, `1.26+`, `1.30+`) or deprecated; bindings must branch by runtime version.
- **Non-introspectable constructors** may require manual binding support.
- **Format ambiguity/failures**: many converters return `UNKNOWN`, `INVALID`, `NULL`, or `FALSE`; callers must treat these as expected outcomes.
- **Caps assumptions**: some APIs require fixed caps or DMA-DRM-specific caps (`gst_video_is_dma_drm_caps` check).
- **Async context assumptions**: `convert_sample_async` callback thread-context behavior matters for UI/mainloop integrations.

### Study notes
- Read this chunk as **API metadata**, not implementation logic; behavior details live in referenced C files.
- Build a quick map of:
  - deprecated → replacement,
  - C free functions → `moved-to` methods,
  - sync vs async conversion paths,
  - standard-mapping families (ISO/H.273/H.264/H.265) for color correctness.
