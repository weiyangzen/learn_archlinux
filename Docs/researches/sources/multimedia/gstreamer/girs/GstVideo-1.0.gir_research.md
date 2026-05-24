# Research: sources/multimedia/gstreamer/girs/GstVideo-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVideo-1.0.gir/chunk-7b3a3d1843fd-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVideo-1.0.gir/chunk-7b3a3d1843fd-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVideo-1.0.gir/chunk-7b3a3d1843fd-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVideo-1.0.gir/chunk-7b3a3d1843fd-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVideo-1.0.gir/chunk-7b3a3d1843fd-00005-of-00006_research.md` |
| 6 | 1310720-1458225 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVideo-1.0.gir/chunk-7b3a3d1843fd-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7b3a3d1843fd-00001-of-00006`

## `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (chunk `chunk-7b3a3d1843fd-00001-of-00006`)

### Purpose
This chunk is the beginning of the GObject-Introspection manifest for `GstVideo` (`libgstvideo-1.0.so.0`). It declares the language-binding surface for GStreamer video APIs: metadata structs, interfaces, enums/bitfields, constants, and many C helper macros.

### Important symbols and configuration
- **Repository/namespace setup**
  - Includes `Gst-1.0` and `GstBase-1.0`; package `gstreamer-video-1.0`; C include `gst/video/video.h`.
- **Metadata and ancillary data**
  - `GstAncillaryMeta` + `GstAncillaryMetaField` for SMPTE-291M ancillary payload carriage.
  - `gst_ancillary_meta_get_info()` for meta registration/introspection.
- **Color balance API**
  - `GstColorBalance` interface (`get_value`, `set_value`, `list_channels`, `value_changed`).
  - `GstColorBalanceChannel` class with `label`, `min_value`, `max_value`.
  - `GstColorBalanceType` enum (hardware vs software).
- **Navigation API (large portion of chunk)**
  - `GstNavigation` interface for UI input over pipelines (key/mouse/touch).
  - Event/message/query constructors/parsers (`event_new_*`, `event_parse_*`, `message_new_*`, `query_*`).
  - `send_event` is deprecated in favor of `send_event_simple` since 1.22.
  - Enums/bitfields: `NavigationCommand`, `NavigationEventType`, `NavigationMessageType`, `NavigationQueryType`, `NavigationModifierType`.
- **Video format/converter/config constants**
  - Caps/meta feature constants (`CAPS_FEATURE_*`, buffer pool options).
  - Video colorimetry strings (`bt709`, `bt2020`, `bt2100-*`, `sRGB`).
  - Converter option keys (`GstVideoConverter.*`: resampler, gamma, matrix, alpha, threads, async tasks, crop/dest rectangles).
  - Format catalog constants (`VIDEO_FORMATS_ALL_STR`, `VIDEO_FORMATS_ANY_STR`, `VIDEO_FORMAT_LAST`).
- **Codec/frame/element macro surface**
  - Macro exports for video decoder/encoder/filter/aggregator/frame/info helpers.
  - Decoder/encoder pad names and stream lock helpers.
- **Newer structs (v1.30)**
  - H.274 SEI-related structs (`GstH274*`) and `gst_h274_user_data_unregistered_copy/free`.
  - HDR10+ limits constants (`GST_VIDEO_HDR10_PLUS_*`).

### Dependencies
- Strong dependency on:
  - **GStreamer core/base types** (`GstEvent`, `GstMessage`, `GstQuery`, `GstMeta`, `GstPad`, `GstObject`).
  - **GLib/GObject** typing/signals/interfaces (`GTypeInterface`, `GObject`, `GList`, properties/signals).
- Generated from multiple gst-video headers (`colorbalance.h`, `navigation.h`, `video-format.h`, `video-converter.h`, `gstvideodecoder.h`, etc.).

### Integration role
- Acts as the authoritative introspection contract used by dynamic language bindings (PyGObject, Rust GIR-generated layers, etc.).
- Encodes API availability (`version="..."`) and deprecations, helping consumers gate features by runtime/library version.
- Connects low-level C ABI names to introspectable namespace symbols.

### Risks and caveats
- **Auto-generated file**: direct edits are non-source-of-truth.
- **Ownership/lifetime pitfalls** in bindings:
  - Many parse APIs return borrowed data vs owned objects; incorrect handling can cause leaks/use-after-free in wrapper code.
- **Version-gated APIs**: using 1.22/1.26/1.30 symbols on older runtimes will fail without guards.
- **Deprecated path**: `send_event` still present; new code should prefer `send_event_simple`.
- **Potential GIR oddities**: duplicated `NavigationModifierType.meta_mask` member appears in this chunk; binding generators should tolerate such inconsistencies.

### Study notes
- Treat this GIR as API index, then cross-check behavior in referenced C headers/sources for semantics.
- For downstream wrapper work, prioritize:
  1. Navigation event/message/query ownership semantics.
  2. Converter option key/value types and defaults.
  3. Version/deprecation matrix for runtime compatibility.
- Later chunks likely contain remaining class/record declarations; re-evaluate integration notes once full file is covered.

### Chunk 2: `chunk-7b3a3d1843fd-00002-of-00006`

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

### Chunk 3: `chunk-7b3a3d1843fd-00003-of-00006`

## CHUNK `chunk-7b3a3d1843fd-00003-of-00006` (`sources/multimedia/gstreamer/girs/GstVideo-1.0.gir`)

### Purpose
This chunk is an introspection schema slice for GStreamer’s video base APIs, mainly:
- `GstVideoDecoder` class methods/properties + subclass vfunc contract (`VideoDecoderClass`)
- `GstVideoEncoder` class methods/properties + subclass vfunc contract (`VideoEncoderClass`)
- Supporting video primitives: `VideoDirection`, `VideoDither`, `VideoDmabufPool`, `VideoFilter`, `VideoFieldOrder`
- Large `VideoFormat` enum and `VideoFormatInfo`/pack-unpack callback metadata

It defines ABI/API shape for language bindings and plugin authors, not implementation logic.

### Important symbols and configuration
- Decoder flow/control: `have_frame`, `have_last_subframe`, `set_packetized`, `set_subframe_mode`, `set_needs_sync_point`, `request_sync_point`, `set_output_state`, `negotiate`.
- Decoder resilience/QoS knobs: properties `automatic-request-sync-points`, `automatic-request-sync-point-flags`, `discard-corrupted-frames`, `max-errors`, `min-force-key-unit-interval`, `qos`.
- Encoder flow/control: `handle_frame` vfunc, `finish_frame`, `finish_subframe`, `drop_frame`, `release_frame`, `set_output_state`, `set_headers`, `negotiate`.
- Encoder QoS/latency knobs: `qos`, `set_qos_enabled`, `get_max_encode_time`, `set_latency`, `min-force-key-unit-interval`.
- Memory/allocation path: `get_allocator`, `set_allocator` (1.30), `prepare_allocator` vfunc (1.30), `VideoDmabufPool` (1.28).
- Format model: exhaustive `VideoFormat` enum (including tiled/DMABUF-special formats), `VideoFormatFlags`, `VideoFormatInfo`, `VideoFormatPack`/`Unpack` callbacks.

### Dependencies
- Heavy dependency on `Gst` core types: `GstElement`, `GstPad`, `GstBuffer`, `GstCaps`, `GstQuery`, `GstSegment`, `GstFlowReturn`, `GstClockTime`.
- Uses `GstBase` (`BaseTransform`, `Adapter`) and `GLib/GObject` (`GList`, `GRecMutex`, type system).
- Integrates with event/query systems (force-key-unit events, QoS, allocation queries, caps negotiation).

### Integration role
- Defines the plugin subclass contract for decoders/encoders/filters in the video pipeline lifecycle: open/start/set_format/handle_frame/negotiate/flush/finish/stop/close.
- Encodes ownership and nullability semantics (`transfer-ownership`, nullable, caller-allocates) that bindings must follow exactly.
- Serves as capability surface for cross-language bindings and downstream element interoperability.

### Risks and gotchas
- Ownership hazards: many frame APIs take/return `transfer-ownership="full"`; misuse can leak or double-free.
- Behavioral toggles are high-impact: sync-point request flags can force discard/corrupt marking of frame ranges.
- `set_output_state()` effect is deferred until next `finish_frame()`, easy source of timing bugs.
- Subframe mode contract is strict; incorrect `have_last_subframe()` usage can stall frame release.
- Version-gated APIs/properties (`1.20`, `1.26`, `1.28`, `1.30`) require runtime compatibility checks in bindings/plugins.
- Deprecated fields/methods (`reset`, old tile fields) remain present; avoid new reliance.

### Study notes
- Read decoder and encoder as mirror state machines with shared patterns (QoS, negotiation, pending-frame queues), but different buffer ownership moments.
- For implementation/debugging, trace in this order: `set_format` → state/caps setup → frame handoff (`handle_frame`) → `finish_*`/`drop_*` → negotiation/allocation callbacks.
- Treat `VideoFormat` + `VideoFormatInfo` as the canonical map for plane/component/tiling math; avoid hardcoding layout assumptions.

### Chunk 4: `chunk-7b3a3d1843fd-00004-of-00006`

## `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (chunk `00004/00006`)

**Purpose**
- This chunk defines a large mid-layer of the GStreamer Video API introspection surface: frame mapping/copying, video metadata schemas, HDR metadata structs, interlace/multiview descriptors, overlay/windowing interfaces, and overlay composition primitives.
- It is primarily contract metadata for language bindings (not algorithm bodies), but the docs encode critical lifecycle and threading rules.

**Important symbols / configuration**
- `GstVideoFrame` ops: `map`, `map_id`, `unmap`, `copy`, `copy_plane`.
- Frame flags: `GstVideoFrameFlags`, `GstVideoFrameMapFlags` (`NO_REF` is notable).
- Core format container: `GstVideoInfo` (+ caps conversion, alignment, interlace-aware setup).
- DMABuf/DRM bridge: `GstVideoInfoDmaDrm` (`drm_fourcc`, `drm_modifier`, `*_from_caps`, `to_caps`, conversion helpers).
- Metadata-heavy structs: `GstVideoMeta`, `GstVideoHDRMeta`, `GstVideoHDR10Plus`, `GstVideoMasteringDisplayInfo`, `GstVideoRegionOfInterestMeta`.
- Transform helpers: `GstVideoMetaTransform`, `GstVideoMetaTransformMatrix` (matrix/point/rectangle transforms, clipping variants).
- Stereo/multiview enums: `GstVideoMultiviewMode`, `GstVideoMultiviewFlags`, `GstVideoMultiviewFramePacking`.
- Orientation and display control interfaces: `GstVideoOrientation`, `GstVideoOverlay` (+ interface structs and virtual methods).
- Overlay composition model: `GstVideoOverlayComposition`, `GstVideoOverlayRectangle`, `GstVideoOverlayCompositionMeta`, format flags.
- Misc conversion policy enums: `VideoGammaMode`, `VideoMatrixMode`, `VideoPrimariesMode`, `VideoPackFlags`.

**Dependencies**
- Heavy coupling to GStreamer core types: `GstBuffer`, `GstCaps`, `GstMeta`, `GstMapInfo`, `GstMapFlags`, `GstStructure`, `GstTagList`.
- GLib/GObject ABI and type system: `GType`, `GQuark`, boxed copy/free funcs, interface vfunc tables.
- Platform/stack-specific integration points: OpenGL texture upload callbacks, DMA-DRM negotiation, native window handles (`guintptr`) for overlay sinks.
- Caps and meta negotiation are central: many APIs convert to/from caps and rely on per-buffer metas.

**Integration role**
- This chunk is the schema glue between pipeline negotiation (`caps`), buffer memory layout (`VideoInfo`, `VideoMeta`), rendering output (`VideoOverlay`), and advanced metadata paths (HDR/ROI/multiview/GL textures).
- It enables sink/transform/plugin interoperability by standardizing:
  - how raw/surface frames are mapped,
  - how geometry/orientation is expressed,
  - how overlays and per-region encoding hints travel downstream.

**Risks / gotchas**
- Mapping lifecycle risk: `gst_video_frame_map*()` must be paired with `unmap`; `NO_REF` flag shifts lifetime responsibility to caller.
- Alignment complexity: `VideoMeta`/`VideoInfo` alignment APIs can fail; deprecated `set_alignment` replaced by `set_alignment_full`.
- Interlace/multiview correctness risk: multiple modes with different buffer/field semantics (`FIELDS`, `ALTERNATE`, frame IDs).
- Overlay threading risk: `prepare-window-handle` is expected in sync bus handler/streaming thread; GUI toolkit calls there can deadlock/crash.
- Writability constraints: overlay rectangle/composition mutation requires writable objects (refcount-sensitive copy/make_writable path).
- Metadata interpretation risk: sequence numbers can change for reasons (e.g., global alpha changes) that do not imply pixel-data changes.
- GI surface nuance: duplicate/alias-like enum members in frame flags appear in this chunk (e.g., `ONEFIELD` plus alias semantics), so consumers should rely on identifiers/docs, not uniqueness assumptions.

**Study notes**
- Treat this GIR region as API contract reference for binding generation and plugin integration behavior.
- For implementation research next, inspect corresponding C files mentioned in docs (`video-frame.c`, `video-info.c`, `gstvideometa.c`, `videooverlay.c`, `video-overlay-composition.c`) to validate edge-case behavior and failure paths.
- Keep a checklist for: map/unmap pairing, caps↔info roundtrips, alignment validity, and overlay thread/context rules.

### Chunk 5: `chunk-7b3a3d1843fd-00005-of-00006`

## CHUNK Notes — `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (`chunk-7b3a3d1843fd-00005-of-00006`)

### Purpose
This chunk is a GIR API description segment for `GstVideo` focused on mid/high-level video utility APIs: resampling/scaling, sink base behavior, timecode, transfer functions, ancillary/VBI handling, navigation events/messages/queries, and a large set of `GstBuffer` video meta attach/get helpers.

### Important symbols and configuration
- **Resampling/scaling**
  - `GstVideoResampler`: `init`, `clear`; config includes `method`, `flags`, phases/taps, in/out sizes, optional `GstStructure`.
  - `GstVideoResamplerMethod`: `nearest`, `linear`, `cubic`, `sinc`, `lanczos`.
  - `GstVideoResamplerFlags`: includes `HALF_TAPS` (interlaced-related optimization).
  - `GstVideoScaler`: `new`, `2d`, `horizontal`, `vertical`, `get_coeff`, `get_max_taps`, `free`; `GstVideoScalerFlags` includes `INTERLACED`.
- **Sink base class**
  - `GstVideoSink` extends `GstBaseSink`.
  - Vfuncs: `show_frame`, `set_info`.
  - Property: `show-preroll-frame` (default `TRUE`).
  - Doc notes default late-frame drop threshold of ~20ms.
- **Timecode subsystem**
  - `GstVideoTimeCode`, `GstVideoTimeCodeConfig`, `GstVideoTimeCodeInterval`, `GstVideoTimeCodeMeta`.
  - Rich constructors/parsers and arithmetic (`add_frames`, `add_interval`, conversions to/from `GDateTime`, string).
  - Flags: `DROP_FRAME`, `INTERLACED`, `DISCONT` (versioned).
- **Color transfer**
  - `GstVideoTransferFunction` enum plus `encode`, `decode`, `from_iso`, `to_iso`, `is_equivalent`.
  - Includes SDR/HDR curves (`BT709`, `BT2020`, `SMPTE2084`, `HLG`, etc.).
- **Ancillary/VBI/SEI metadata**
  - `GstVideoVBIEncoder` / `GstVideoVBIParser` APIs.
  - `GstVideoSEIUserDataUnregisteredMeta`.
  - Many `gst_buffer_add_*_meta` and `gst_buffer_get_*_meta` helpers (AFD, bar, caption, HDR, DSC, ROI, overlay, timecode, GL texture upload, etc.).
- **Navigation API surface**
  - Event/message/query builders/parsers for key/mouse/touch/navigation commands.
  - Many entries marked `moved-to="Navigation.*"` (namespace migration in bindings).

### Dependencies and integration role
- Depends heavily on **GStreamer core/base** types: `GstBuffer`, `GstMeta`, `GstCaps`, `GstStructure`, `GstEvent`, `GstMessage`, `GstQuery`, `GstBaseSink`.
- Uses **GLib/GObject** primitives: `GType`, `GDateTime`, `GQuark`, boxed copy/free callbacks.
- Encodes interoperability with external standards (SMPTE, ITU-T H.273, ISO/IEC 23001-8, ARIB, H.264/H.265 SEI).
- Integration role: this GIR layer defines what language bindings and introspection consumers can see/call for video pipeline metadata/control behavior.

### Risks and gotchas
- **Introspection gaps**: many helpers are `function-macro` or `introspectable="0"`; bindings may miss them.
- **Version gating**: symbols appear across `1.6`→`1.30`; runtime feature checks are necessary.
- **Ownership/nullable semantics**: mixed transfer rules (`full`, `none`, nullable outputs) can cause leaks or misuse.
- **Timecode validity constraints**: constructors may create invalid values; callers must validate.
- **Multiplicity assumptions**: docs repeatedly note buffers may contain multiple metas; “get first meta” helpers can be misleading.
- **Deprecations/migrations**: e.g., deprecated `center_rect`, moved navigation functions; older codepaths may rot.

### Study notes
- Treat this as an API contract map; pair with corresponding headers/sources named in `source-position`/`filename` docs for behavior details.
- Prioritize deep reading of: `video-resampler.*`, `video-scaler.*`, `gstvideotimecode.*`, `video-anc.*`, `navigation.*`, `gstvideometa.*`.
- This chunk starts/ends mid-file, so surrounding symbols (before/after) are not visible and should be reconciled with adjacent chunks.

### Chunk 6: `chunk-7b3a3d1843fd-00006-of-00006`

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
