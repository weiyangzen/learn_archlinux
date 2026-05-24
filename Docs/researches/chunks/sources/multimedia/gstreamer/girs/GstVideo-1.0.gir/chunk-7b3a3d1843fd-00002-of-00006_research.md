## CHUNK Notes: `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (bytes 262144–524288)

**Purpose**
- This chunk is GIR introspection metadata for GStreamer video APIs, covering low-level format/layout macros, metadata structs, conversion/color helpers, aggregation primitives, codec frame/state abstractions, and the `GstVideoDecoder` base-class contract.
- It documents C symbols, type system bindings (`glib:type-name`, `get-type`), version gates, and virtual-method surfaces for subclass/plugin authors.

**Important symbols and configuration**
- `GST_VIDEO_INFO_*` macro family: format/size/stride/plane/field/chroma/multiview accessors; mostly `introspectable="0"` (C macro convenience, not direct GI calls).
- Resampler/scaler option keys as string constants (`VIDEO_RESAMPLER_OPT_*`, `VIDEO_SCALER_OPT_DITHER_METHOD`) for `GstStructure`-based config.
- Video tiling helpers (`VIDEO_TILE_*`) encode/decode tile mode and stride packing.
- `VideoAggregator`, `VideoAggregatorPad`, `VideoAggregatorConvertPad`, `VideoAggregatorParallelConvertPad`: aggregation/compositing pipeline with vfuncs for frame prep, conversion info, output caps, and parallel conversion hooks (`get_execution_task_pool`, `prepare_frame_start/finish`).
- Metadata records: `VideoAFDMeta`, `VideoBarMeta`, `VideoCaptionMeta`, `VideoCropMeta`, `VideoCodecAlphaMeta`, `VideoDSC*Meta`, plus ancillary payload structs/enums.
- Conversion/color pipeline types: `VideoConverter`, `VideoChroma*`, `VideoColor*`, `VideoColorimetry`, HDR light-level/color-volume records.
- Codec runtime state: `VideoCodecFrame`, `VideoCodecState`, `VideoCodecFrameFlags`; decoder base class `VideoDecoder` with extensive vfunc + helper API surface.

**Dependencies**
- Core GStreamer and base libs: `Gst`, `GstBase`, `GstVideo`, `GObject/GLib` (`GType`, `GstCaps`, `GstBuffer`, `GstMeta`, `GstTaskPool`, `GstStructure`, `GList`, etc.).
- External standards embedded in semantics/docs: ATSC A/53, SMPTE ST2016/ST2094/ST334/H.274, ITU-T H.273, ISO/IEC 23001-8, CEA-861.
- Versioned API availability is explicit (`1.6`, `1.16`, `1.18`, `1.20`, `1.22`, `1.28`, `1.30`).

**Integration role**
- Serves as the machine-readable contract between C headers and language bindings/plugin codegen.
- Defines subclass extension points for compositors (`VideoAggregator*`) and decoders (`VideoDecoder`), and metadata propagation/transform behavior across buffers.
- Connects negotiated caps/colorimetry/HDR metadata with runtime conversion and allocation logic.

**Risks / gotchas**
- Many key macros are non-introspectable: bindings/users must use equivalent functions/fields, not expect GI exposure.
- Lifetime constraints are strict in aggregator pad getters (`get_current_buffer`, `get_prepared_frame` valid only during specific vfunc windows).
- Async conversion path (`gst_video_converter_frame` with async option) requires `frame_finish`; omission risks races/incomplete output.
- `VideoDecoder` subframe mode is easy to misuse (ownership, marker handling, finish/drop sequencing, shared `output_buffer` synchronization).
- API-version skew risk: symbols/properties introduced in later versions can silently break on older runtime.
- Chunk shows duplicated/aliased `VideoBufferFlags` entries (`onefield` appears multiple times, aliases for top/bottom field semantics), which can confuse codegen or reviewers if not interpreted as aliases.
- Some docs indicate parameter constraints (for example plane-height macro invalid for tiled formats, metadata padding caveats); misuse can produce incorrect layout math.

**Study notes**
- Treat this as a partial view: ends mid-`VideoDecoder` method list (`get_latency` truncated), so decoder API review is incomplete.
- For implementation work, cross-read corresponding headers mentioned in `source-position` (`video-info.h`, `gstvideoaggregator.h`, `gstvideodecoder.h`, `video-color.h`, `video-hdr.h`, `video-anc.h`, `video-converter.h`).
- Build a quick map of “macro-only vs callable symbol” to avoid binding-layer dead ends.
