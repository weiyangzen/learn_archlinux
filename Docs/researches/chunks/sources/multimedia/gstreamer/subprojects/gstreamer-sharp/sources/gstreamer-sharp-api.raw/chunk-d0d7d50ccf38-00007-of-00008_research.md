## `sources/multimedia/gstreamer/subprojects/gstreamer-sharp/sources/gstreamer-sharp-api.raw` (chunk `00007/00008`)

### Purpose
This chunk is GIR-like API metadata used to generate `gstreamer-sharp` bindings. It covers a large part of `GstVideo` (object model, boxed/struct types, meta APIs, utility globals, constants) and begins `GstWebRTC` enums/objects.

### Important symbols and configuration
- **Video class hierarchy + vfuncs**
  - `GstVideoDecoder`, `GstVideoEncoder`, `GstVideoFilter`, `GstVideoSink`, `GstVideoAggregatorPad` variants.
  - Extensive virtual methods (`open/close/start/stop`, format negotiation, allocation, event/query handling).
  - Many version-gated additions (`1.18`, `1.20`, `1.22`, `1.24`, `1.26`, `1.28`, `1.30`).
- **Core boxed/struct data models**
  - `GstVideoInfo`, `GstVideoFrame`, `GstVideoCodecFrame`, `GstVideoCodecState`.
  - Timecode types: `GstVideoTimeCode`, `GstVideoTimeCodeInterval`, `GstVideoTimeCodeMeta`.
  - DMA/DRM bridge: `GstVideoInfoDmaDrm`, `GstVideoDmabufPool`.
- **Metadata ecosystem**
  - Meta structs + `GetInfo`/API type funcs: crop, caption, ROI, HDR/HDR10+, mastering display, content light level, affine transform, GL upload, overlay composition, SEI unregistered, ancillary/VBI.
  - Global `gst_buffer_add_*` helpers mirror those metas.
- **Global utility surface**
  - Colorimetry/transfer/primaries conversion helpers.
  - Format conversion (`fourcc`, string, caps helpers), frame mapping helpers, force-keyunit event builders/parsers.
  - Navigation event/message/query constructors/parsers.
- **Constants block**
  - Feature/caps/meta tags and converter/resampler option keys (stringly-typed configuration contract).
  - Video format sets (`VIDEO_FORMATS_ALL_STR`, `VIDEO_FORMATS_ANY_STR`), limits (`VIDEO_MAX_PLANES`, HDR10+ limits), decoder/encoder pad names.

### Dependencies
- Heavy dependency on `Gst`, `GstBase`, `GstVideo`, `GObject`, `GLib` type system.
- Uses many pointer-heavy interop types: `GstBuffer*`, `GstCaps*`, `GstStructure*`, `GList*`, callbacks, destroy notifiers, `GError**`.
- WebRTC section introduces dependency on `gstwebrtc-1.0` types (`GstWebRTC*` enums/objects).

### Integration role
This file is the binding contract between native GStreamer C ABI and managed C# wrappers. Generator output quality (naming, ownership, nullability, version gating, callback marshaling) is directly determined by this metadata.

### Risks / binding hazards observed in this chunk
- Frequent `<warning>missing glib:type-name</warning>` indicates weaker introspection fidelity and potential generator fallbacks.
- Complex ownership markers (`owned="true"`, `pass_as="out/ref"`) create high leak/UAF risk if wrappers mis-handle transfer semantics.
- C# naming friction:
  - method name `2d` (`gst_video_scaler_2d`) and empty name entry in `VideoChromaResample` need sanitized managed names.
  - signal rename collisions already noted (`close`, `send-data`, `send-string`).
- Version strings appear inconsistent in places (`1.16.`, `1.16.` style), which may break strict version parsing.
- Large string constants and huge format lists increase chance of escaping/parsing issues in generated code.
- Chunk ends mid-definition (`WebRTCICE.SetRemoteCredentials`), so full method set must be validated against next chunk.

### Study notes
- Cross-check generated C# for:
  - pointer arrays and fixed-size buffers (`array_len`) marshaling,
  - callback lifetime (`scope`, `destroy`) correctness,
  - method/property availability by version.
- Verify how generator normalizes problematic names (`2d`, blank method name) and deprecated APIs.
- Continue with next chunk to complete `GstWebRTCICE` and related object contracts before drawing final WebRTC conclusions.
