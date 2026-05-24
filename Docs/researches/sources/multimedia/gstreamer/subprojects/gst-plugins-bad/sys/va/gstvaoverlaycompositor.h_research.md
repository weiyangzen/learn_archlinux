# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaoverlaycompositor.h

Source group: `group-024610-cfba86c199d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvajpegenc.c`
- **Purpose:** VA-API JPEG encoder element (`vajpegenc`) built on `GstVaBaseEnc`; converts raw video/VA surfaces to `image/jpeg`.
- **Important symbols/config:** `GstVaJpegEnc` state (quality, sampling factors, quant/huffman caches); property `quality` (0–100, default 50); caps negotiation in `gst_va_jpeg_enc_reconfig()`; packed header generation via `_jpeg_create_and_add_packed_segments()`.
- **Dependencies:** GStreamer VA base encoder stack (`gstvabaseenc.h`, `gstvaencoder.h`), libva JPEG structs, JPEG bitwriter/parser helpers (`gstjpegbitwriter`), profile helpers (`gstvaprofile`), display capability queries.
- **Integration role:** Registers per-device encoder type in `gst_va_jpeg_enc_register()`, filters sink caps to supported formats, negotiates output caps (`image/jpeg` + colorspace/sampling fields), pushes encoded frames to base encoder output queue.
- **Risks:** Quantization scaling appears inconsistent: scaled tables are generated for headers, but VA quant matrix filling copies from unscaled tables; quality change after first frame may not refresh cached quant tables (`has_quant_tables` gate). Assertions on sampling assumptions could abort on unexpected formats.
- **Study notes:** Good reference for VA packed JPEG header assembly (SOI/APP0/DQT/SOF/DHT/SOS) and for driver capability guarding (`VAConfigAttribEncJPEG`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvajpegenc.h`
- **Purpose:** Public declaration for JPEG encoder registration function.
- **Important symbols/config:** `gst_va_jpeg_enc_register(plugin, device, sink_caps, src_caps, rank, entrypoint)`.
- **Dependencies:** `gstvadevice.h`, VA entrypoint type.
- **Integration role:** Included by plugin bootstrap code to register `vajpegenc` instances per VA device/entrypoint.
- **Risks:** Minimal; correctness depends on caller passing matching caps and `VAEntrypointEncPicture`.
- **Study notes:** Thin API surface; all behavior lives in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvampeg2dec.c`
- **Purpose:** VA-API MPEG-2 decoder element (`vampeg2dec`) using `GstMpeg2Decoder` + `GstVaBaseDec`.
- **Important symbols/config:** Profile mapping (`_map_profile`, `_get_profile`), chroma-to-RT format mapping (`_get_rtformat`), decode callbacks (`new_sequence/new_picture/start_picture/decode_slice/end_picture/output_picture`).
- **Dependencies:** GStreamer MPEG-2 parser/decoder base classes, VA decode param buffers (`VAPictureParameterBufferMPEG2`, `VAIQMatrixBufferMPEG2`, `VASliceParameterBufferMPEG2`), VA base decoder utilities.
- **Integration role:** Negotiates profile/format/resolution changes, allocates output surfaces, uploads picture/quant/slice params, triggers decode, returns frames via base-dec output pipeline.
- **Risks:** Driver-specific fallback for missing refs (Mesa errors vs Intel reusing current surface) may hide stream issues; assumes extension structures are valid where dereferenced; mixed field/frame handling is subtle and easy to regress.
- **Study notes:** Useful example of MPEG-2 reference handling and per-slice VA buffer submission flow.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvampeg2dec.h`
- **Purpose:** Public registration declaration for MPEG-2 decoder.
- **Important symbols/config:** `gst_va_mpeg2_dec_register(plugin, device, sink_caps, src_caps, rank)`.
- **Dependencies:** `gstvadevice.h`.
- **Integration role:** Entry point used by plugin init to expose `vampeg2dec`.
- **Risks:** None in header; runtime behavior depends on device caps/profile support.
- **Study notes:** Standard VA codec registration header pattern.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaoverlaycompositor.c`
- **Purpose:** `vaoverlaycompositor` element; composites `GstVideoOverlayCompositionMeta` rectangles into video using VA video processing.
- **Important symbols/config:** Caps feature conversion helpers (`_convert_to_dma_drm`, `_complete_caps_features`), overlay pool/cache structs, `MAX_OVERLAY_POOLS=10`, sample generator (`_sample_next`) used by `gst_va_filter_compose()`.
- **Dependencies:** VA filter/compose APIs, VA buffer importer, GstVideoOverlay APIs, GstVaBaseTransform, DMABuf/DRM format conversion helpers.
- **Integration role:** Negotiates whether to pass-through or render overlay meta; imports overlay rectangles to VA-compatible buffers; composites frame + rectangles into output VA surface.
- **Risks:** Pool lookup matches only width/height (format/modifier mismatch risk); overlay cache keyed by rectangle pointer identity (stale cache risk if object reused with changed pixels); per-frame list churn (`g_slist_length`, list scans) may affect performance with many overlays.
- **Study notes:** Strong reference for cross-memory caps feature completion (VA/DMABuf/system memory) and hardware-side overlay composition design.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaoverlaycompositor.h`
- **Purpose:** Public registration declaration for overlay compositor element.
- **Important symbols/config:** `gst_va_overlay_compositor_register(plugin, device, rank)`.
- **Dependencies:** `gstvadevice.h`.
- **Integration role:** Plugin init hook to register per-device compositor type/name.
- **Risks:** None in header.
- **Study notes:** Minimal wrapper; implementation complexity is in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvapluginutils.c`
- **Purpose:** Shared VA plugin utility helpers for display creation, feature naming, and fallback pool creation.
- **Important symbols/config:** `gst_va_display_platform_new()`, `gst_va_create_feature_name()`, `gst_va_create_other_pool()`.
- **Dependencies:** Platform-specific VA display backends (Win32 vs DRM), GstVideoBufferPool, `GstVaDevice` metadata (`index`, `render_device_path`).
- **Integration role:** Centralizes per-device unique element naming/rank adjustment and cross-platform display instantiation used by many VA codec elements.
- **Risks:** Rank is decremented for non-primary devices, affecting autoplug behavior; naming depends on device path basename, so unusual paths may affect feature names.
- **Study notes:** This file explains why only device index 0 gets canonical element names (`vah264dec` style), others get suffixed variants.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvapluginutils.h`
- **Purpose:** Declarations/macros for VA plugin utility layer.
- **Important symbols/config:** `GST_IS_VA_DISPLAY_PLATFORM`, `GST_VA_DEVICE_PATH_PROP_DESC`, helpers declared above.
- **Dependencies:** `<gst/va/gstva.h>`, `gstvadevice.h`.
- **Integration role:** Shared include for codec/filter registration modules.
- **Risks:** Macro behavior differs by OS (`G_OS_WIN32`), so diagnostics/property docs vary per platform.
- **Study notes:** Good index for utility APIs consumed across `sys/va`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaprofile.c`
- **Purpose:** VA profile-to-codec/caps/name mapping table and query functions.
- **Important symbols/config:** `profile_map[]` (VAProfile, codec FOURCC, human/profile names, media type, caps strings, decoder-compatible caps), API functions `gst_va_profile_codec/name/from_name/caps`.
- **Dependencies:** libva profile enums, GStreamer caps parsing/creation.
- **Integration role:** Used by encoders/decoders for profile naming, sink/src caps creation, and profile lookup from stream profile names.
- **Risks:** Table-driven mapping requires upkeep as VA/GStreamer profiles evolve; malformed caps fragments in table entries would fail at runtime; conditional VVC entries depend on VA version macros.
- **Study notes:** Core translation layer for all VA codec elements; decoder entrypoint gets broader compatible caps for select profiles (e.g., HEVC, VVC).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaprofile.h`
- **Purpose:** Public codec enum and profile helper declarations.
- **Important symbols/config:** `GstVaCodecs` FOURCC enum (`AV1`, `H264`, `HEVC`, `VP9`, etc.); declarations for profile/caps/name conversion helpers.
- **Dependencies:** `gst/gst.h`, `va/va.h`.
- **Integration role:** Shared interface between codec modules and profile mapping implementation.
- **Risks:** Enum/caps mapping consistency relies on synchronized updates with `gstvaprofile.c`.
- **Study notes:** Central header when tracing codec ID flow in VA modules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp8dec.c`
- **Purpose:** VA-API VP8 decoder element (`vavp8dec`) plus alpha wrapper bin registration (`vavp8alphadecodebin`).
- **Important symbols/config:** VP8 decode callbacks (`new_sequence/new_picture/decode_picture/end_picture/output_picture`), quant/probability/picture/slice VA buffer fill helpers, fixed profile `VAProfileVP8Version0_3`.
- **Dependencies:** `GstVp8Decoder`, VP8 parser structs, VA decode buffer types for VP8, VA base decoder utilities, alpha decode bin helper.
- **Integration role:** Validates stream version/profile, configures decoder/output surfaces, uploads VP8 syntax to VA, outputs decoded frames, and optionally registers alpha-bin wrapper that instantiates two decoders.
- **Risks:** Assumes parser-provided header/partition values are valid; limited profile handling (only versions 0–3 profile); comments mention alpha wrapper internals with minor doc typo.
- **Study notes:** Good reference for VP8 VA param translation (segmentation, loop filter, bool coder context).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp8dec.h`
- **Purpose:** Public registration declaration for VP8 decoder.
- **Important symbols/config:** `gst_va_vp8_dec_register(plugin, device, sink_caps, src_caps, rank)`.
- **Dependencies:** `gstvadevice.h`.
- **Integration role:** Hook for plugin init registration.
- **Risks:** None in header.
- **Study notes:** Standard codec registration declaration.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp8enc.c`
- **Purpose:** VA-API VP8 encoder (`vavp8enc` / `vavp8lpenc`) on `GstVaBaseEnc` with configurable RC/GOP/filtering.
- **Important symbols/config:** Rich property set (`bitrate`, `rate-control`, `qp`, `min/max-qp`, `target-usage`, `cpb-size`, `key-int-max`, `mbbrc`, filter/sharpness); GOP logic in `gst_va_vp8_enc_reorder_frame()`; RC normalization in `_vp8_ensure_rate_control()`; VA param submission (sequence/frame/quant/HRD/fps/quality).
- **Dependencies:** VA encoder API, `gstvp8parser` types, VA display capability queries, base encoder helper APIs for generic RC/HRD parameters.
- **Integration role:** Negotiates caps/profile/format, chooses keyframes, configures RC according to hardware support, encodes frames, marks sync/delta flags, registers per-device regular and low-power entrypoint variants.
- **Risks:** Many runtime property changes trigger reconfig; unsupported combinations are coerced silently to defaults; one-shot sequence/RC parameter injection on keyframes depends on robust frame numbering; implementation intentionally uses only `last_ref` (no distinct golden/altref strategy), impacting compression efficiency.
- **Study notes:** Strong example of hardware-aware RC policy adaptation and property back-propagation (`update_property_uint`) in GStreamer encoder elements.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp8enc.h`
- **Purpose:** Public registration declaration for VP8 encoder.
- **Important symbols/config:** `gst_va_vp8_enc_register(plugin, device, sink_caps, src_caps, rank, entrypoint)`.
- **Dependencies:** `gstvadevice.h`, VA entrypoint.
- **Integration role:** Plugin bootstrap entry for both `EncSlice` and `EncSliceLP` variants.
- **Risks:** Caller must pass supported entrypoint or registration fails by contract.
- **Study notes:** Mirrors JPEG encoder registration signature.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp9dec.c`
- **Purpose:** VA-API VP9 decoder (`vavp9dec`) with dynamic resolution handling and optional alpha wrapper bin.
- **Important symbols/config:** Profile/rt-format mapping (`_get_profile`, `_get_rtformat`), decode callbacks, segmentation update logic (`_update_segmentation`), custom negotiate path enabling `gst_va_decoder_update_frame_size()` without full reopen.
- **Dependencies:** `GstVp9Decoder`, VP9 DPB/segmentation helpers, VA VP9 picture/slice structs, VA base decoder, alpha decode bin helper.
- **Integration role:** Maps VP9 headers to VA params/slice data, handles stream profile/bit-depth/chroma changes, supports in-stream resolution changes, outputs via base-dec process path.
- **Risks:** Two likely correctness issues visible in code: `subsampling_y` is assigned from `frame_hdr->subsampling_x` in pic params; `gst_va_vp9_dec_duplicate_picture()` sets user data on `picture` instead of `new_picture`, which can break duplicate-picture path semantics.
- **Study notes:** Important file for dynamic-resolution decoder behavior and VP9 segmentation/filter-level derivation used by hardware slice params.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvavp9dec.h`
- **Purpose:** Public registration declaration for VP9 decoder.
- **Important symbols/config:** `gst_va_vp9_dec_register(plugin, device, sink_caps, src_caps, rank)`.
- **Dependencies:** `gstvadevice.h`.
- **Integration role:** Plugin-level registration hook for `vavp9dec`.
- **Risks:** None in header itself.
- **Study notes:** Final thin registration interface in this work item group.

