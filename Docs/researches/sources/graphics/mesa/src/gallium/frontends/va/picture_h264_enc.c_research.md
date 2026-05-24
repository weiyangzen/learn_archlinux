# Research: sources/graphics/mesa/src/gallium/frontends/va/picture_h264_enc.c

Source group: `group-021211-f6b0db7b796b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/va/buffer.c`
- **Purpose:** Implements VA buffer lifecycle (`create/map/unmap/info/destroy`), external-handle export/import refcounting, and encode feedback retrieval.
- **Important symbols/config:** `vlVaCreateBuffer`, `vlVaMapBuffer2` (VA 1.21), `vlVaAcquireBufferHandle`/`vlVaReleaseBufferHandle`, `vlVaSyncBuffer` (VA 1.15), `vlVaGetBufferFeedback`; `VA_MAPBUFFER_FLAG_*`; platform split (`DRM_PRIME` vs Win32 handle types).
- **Dependencies:** Gallium `pipe_context` map/unmap, `pipe_resource`, `winsys_handle`, Mesa handle table, context/decoder fence APIs, VA coded-buffer metadata structs.
- **Integration role:** Core bridge between libva buffer IDs and Gallium resources; also converts encoder feedback metadata into VA `VACodedBufferSegment` chains.
- **Risks:** `REALLOC` result is assigned directly in `vlVaBufferSetNumElements` (potential pointer-loss pattern on alloc failure); map/unmap behavior differs by default flags and entrypoint; exported buffers are blocked from map/unmap/destroy paths until handle release.
- **Study notes:** Track lifetime coupling among `buf->ctx`, `buf->fence`, `buf->feedback`, and `coded_surf`; metadata-driven segment-chain rebuild logic is key for AV1/H26x encode correctness.

### `sources/graphics/mesa/src/gallium/frontends/va/config.c`
- **Purpose:** Exposes VA profile/entrypoint/config capability queries and validates config creation against Gallium codec/format capabilities.
- **Important symbols/config:** `vlVaQueryConfigProfiles`, `vlVaQueryConfigEntrypoints`, `vlVaGetConfigAttributes`, `vlVaCreateConfig`; `get_screen_supported_va_rt_formats`; many `VA_CHECK_VERSION` blocks (AV1, JPEG decode crop, tile limits, HEVC/AV1 feature attrs).
- **Dependencies:** `vl_codec_supported`, `ProfileToPipe`/`PipeToProfile`, `pscreen->get_video_param`, `pscreen->is_video_format_supported`, VA attribute unions.
- **Integration role:** Capability translation layer from Gallium caps to VA API contract; determines whether downstream context/surface creation is legal.
- **Risks:** Large switch matrix can drift from driver capability semantics; some defaults are “legacy behavior” (e.g., fixed RC modes) and may over-advertise if backend behavior differs.
- **Study notes:** For debugging app negotiation failures, inspect `VAConfigAttribRTFormat`, RC mode mapping (`VA_RC_*` -> `PIPE_H2645_ENC_RATE_CONTROL_METHOD_*`), and packed-header validation logic.

### `sources/graphics/mesa/src/gallium/frontends/va/context.c`
- **Purpose:** Driver entry/init/terminate and VA context create/destroy implementation; wires VA vtables and Gallium screens/pipe contexts.
- **Important symbols/config:** `VA_DRIVER_INIT_FUNC`, `vtable`/`vtable_vpp`, multi-display backend creation (X11/DRM/Wayland/Win32), `vlVaCreateContext`, `vlVaDestroyContext`.
- **Dependencies:** winsys screen constructors (`vl_drm_screen_create`, `vl_dri3_screen_create`, etc.), `pipe_create_multimedia_context`, compositor init, Mesa sets/hash/dynarray utilities.
- **Integration role:** Root object graph owner (`vlVaDriver`), installs all frontend entrypoints, and initializes per-context codec descriptors for decode/encode/VPP.
- **Risks:** Complex backend selection/fallback chain; lock ordering (`drv->mutex` + `context->mutex`) must remain consistent across files; cleanup paths are extensive and sensitive to partial init.
- **Study notes:** Decode contexts are often codec-created lazily later (not always in `CreateContext`), while encode contexts eagerly create codec; teardown code is format-specific (H264/H265/AV1 state cleanup).

### `sources/graphics/mesa/src/gallium/frontends/va/decode.c`
- **Purpose:** Dispatches decode buffer types and assembles decode bitstream inputs per codec.
- **Important symbols/config:** `vlVaHandleDecBufferType`, `handlePictureParameterBuffer`, `handleVASliceDataBufferType`, `bufHasStartcode`, protected path `handleVAProtectedSliceDataBufferType`.
- **Dependencies:** codec-specific handlers (`vlVaHandle*H264/HEVC/AV1/...`), VLC bit parsing helper, context dynarrays for bitstream fragments.
- **Integration role:** Normalizes app-provided decode buffers (adds start codes/headers when needed), initializes decoder when references become known, and prepares `decode_bitstream` payloads consumed in `picture.c`.
- **Risks:** Heuristic start-code injection can conflict with malformed/edge stream layouts; protected-playback key handling depends on app buffer semantics; slice offset accumulation workaround is stateful.
- **Study notes:** JPEG/VC1/HEVC special header paths are important when troubleshooting “works in one app, fails in another” bitstream formatting differences.

### `sources/graphics/mesa/src/gallium/frontends/va/display.c`
- **Purpose:** Implements display attribute query/get/set stubs for VA display metadata.
- **Important symbols/config:** `vlVaQueryDisplayAttributes`, `vlVaGetDisplayAttributes`; VA 1.15 `VADisplayPCIID`.
- **Dependencies:** `pipe_screen->caps.vendor_id/device_id`.
- **Integration role:** Small capability surface for apps querying display identity; mostly unimplemented beyond PCI ID reporting.
- **Risks:** Minimal API coverage (`SetDisplayAttributes` unimplemented) can break apps expecting mutable display attributes.
- **Study notes:** Attribute loop increments pointer (`attr_list++`); behavior is intentionally narrow and version-gated.

### `sources/graphics/mesa/src/gallium/frontends/va/encode.c`
- **Purpose:** Central dispatcher for encode-side VA buffer types and misc parameter handling.
- **Important symbols/config:** `vlVaHandleEncBufferType`, helpers for misc types (rate control, frame rate, quality, HRD, ROI, intra refresh, max slice/frame size), quality bitfield mapping (`vlVaHandleVAEncMiscParameterTypeQualityLevel`).
- **Dependencies:** codec-specific encode handlers (H264/H265/AV1 files), VA misc parameter structs, Gallium encode descriptors in `context->desc.*enc`.
- **Integration role:** Converts generic VA encode control buffers into codec descriptor state before `begin_frame/encode_bitstream/end_frame`.
- **Risks:** Many parameters are silently ignored for unsupported profiles; ROI path rejects priority-mode ROI and enforces max regions; misuse of misc ordering by apps can leave partial state.
- **Study notes:** This file is glue/orchestration; actual per-codec semantics live in `picture_*_enc.c`.

### `sources/graphics/mesa/src/gallium/frontends/va/image.c`
- **Purpose:** VA image format listing, image object creation/derivation, and image<->surface transfers.
- **Important symbols/config:** static `formats[]`, `vlVaCreateImage`, `vlVaDeriveImage`, `vlVaGetImage`, `vlVaPutImage`, `vlVaUploadImage`.
- **Dependencies:** Gallium resource map/subdata, `vl_video_buffer_adjust_size`, postproc compositor (`vlVaPostProcCompositor`) for format/size conversion.
- **Integration role:** CPU-visible image path for apps needing raw image access or upload, including derived-image zero-copy-ish mapping from surface resources.
- **Risks:** `vlVaCreateImage` failure after handle insertion can leak image object/handle unless cleaned elsewhere; derive-image requires contiguous plane capability for multi-plane formats; mutex is held during potentially expensive mapping/copy loops.
- **Study notes:** Conversion path allocates temp surface and uses VPP compositor; direct path requires format/geometry exact match.

### `sources/graphics/mesa/src/gallium/frontends/va/meson.build`
- **Purpose:** Build manifest for Gallium VA frontend static library.
- **Important symbols/config:** `VA_DRIVER_INIT_FUNC` macro define from libva version; conditional source inclusion by codec/features (`_codecs`, `with_video_encode`, `with_gfx_compute`).
- **Dependencies:** libva headers, X11/XCB, libdrm, Mesa util deps; compile-time codec feature set drives which `picture_*.c` units are built.
- **Integration role:** Controls frontend feature surface at build time; missing source units directly remove runtime capability paths.
- **Risks:** Capability mismatch can occur if runtime advertises features not aligned with build flags/driver backend.
- **Study notes:** `encode.c` is only compiled when `with_video_encode`; AV1/H26x handler files are codec-gated independently.

### `sources/graphics/mesa/src/gallium/frontends/va/picture.c`
- **Purpose:** Implements `BeginPicture/RenderPicture/EndPicture` pipeline and context/surface/buffer association logic.
- **Important symbols/config:** `vlVaBeginPicture`, `vlVaRenderPicture`, `vlVaEndPicture`, `vlVaSetSurfaceContext`, `vlVaAddRawHeader`, AV1 film-grain output routing.
- **Dependencies:** decode/encode dispatchers, postproc/VPP paths, Gallium codec frame APIs (`begin_frame/decode_bitstream/encode_bitstream/end_frame`), fence handling.
- **Integration role:** Execution hub that consumes parsed buffers, drives codec operations, manages per-picture state, fences, and coded-buffer feedback linkage.
- **Risks:** Long critical sections under `drv->mutex`; many state transitions rely on strict call ordering (`Begin -> Render -> End`); context/surface fence ownership is subtle across decode/encode/VPP.
- **Study notes:** Key debugging checkpoints are `needs_begin_frame`, `context->target_id`, `bs.buffers` flush behavior, and encoded feedback metadata request setup.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_av1.c`
- **Purpose:** Maps VA AV1 decode picture/slice parameters into Gallium AV1 decode descriptors.
- **Important symbols/config:** `vlVaHandlePictureParameterBufferAV1`, `vlVaHandleSliceParameterBufferAV1`, `tile_info`; constants for AV1 limits.
- **Dependencies:** VA AV1 structs, surface lookup via handle table, AV1 descriptor fields in `context->desc.av1`.
- **Integration role:** Codec-specific decode state population for AV1, including tiles, segmentation, loop filter/restoration, film grain, and reference frames.
- **Risks:** Slice arrays are capped; overflow only warns once and drops remaining slices; many direct field copies assume caller-provided struct validity.
- **Study notes:** `current_frame_id` behavior differs when film grain apply flag is set; tile layout derivation is critical for decode correctness.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_av1_enc.c`
- **Purpose:** AV1 encode parameter handling, DPB/reference management, and packed-header parsing (OBU-level) for metadata/frame semantics.
- **Important symbols/config:** `vlVaHandleVAEnc*AV1` family, `av1_sequence_header`, `av1_frame_header`, `vlVaHandleVAEncPackedHeaderDataBufferTypeAV1`, tile-group handling.
- **Dependencies:** VLC bitreader, VA AV1 encode structs, Gallium AV1 encode descriptor structures.
- **Integration role:** Converts VA AV1 encode control buffers into fully populated `context->desc.av1enc` state, including rate control, HRD, frame type, refs, and raw headers.
- **Risks:** Parser is complex and mostly trusts bitstream structure; DPB reuse/eviction logic is stateful and easy to regress; tile-group count is bounded (`VA_STATUS_ERROR_NOT_ENOUGH_BUFFER` on overflow).
- **Study notes:** This file does both declarative mapping and bitstream introspection, so bugs can come from either VA param flow or packed-header parse path.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_h264.c`
- **Purpose:** H.264 decode parameter translation from VA buffers into Gallium `pipe_h264_picture_desc`.
- **Important symbols/config:** `vlVaHandlePictureParameterBufferH264`, `vlVaHandleIQMatrixBufferH264`, `vlVaHandleSliceParameterBufferH264`, `resetReferencePictureDesc`.
- **Dependencies:** VA H.264 picture/iq/slice structs, surface lookup, decoder max reference handling.
- **Integration role:** Sets SPS/PPS-like fields, reference lists, and per-slice placement metadata used by decode submission.
- **Risks:** Dynamic decoder recreation when `max_references` changes can be disruptive if state assumptions change; slice-count overflow truncates with warning.
- **Study notes:** Carefully track `field_pic_flag`, top/bottom ref flags, and `VA_PICTURE_H264_NON_EXISTING` mapping when investigating reference decode issues.

### `sources/graphics/mesa/src/gallium/frontends/va/picture_h264_enc.c`
- **Purpose:** H.264 encode-specific parameter handling, DPB/reference list management, and packed-header RBSP parsing.
- **Important symbols/config:** `vlVaHandleVAEncPictureParameterBufferTypeH264`, `vlVaHandleVAEncSliceParameterBufferTypeH264`, `vlVaHandleVAEncPackedHeaderDataBufferTypeH264`, SPS/PPS/slice parse helpers.
- **Dependencies:** VA H.264 encode structs, hash table for frame index mapping, `vl_rbsp` parser, Gallium H.264 encode descriptors.
- **Integration role:** Builds per-picture encode state (picture type/QP/refs/DBP), parses raw NAL headers to refine codec controls, and prepares raw headers for driver submission.
- **Risks:** Packed-header parser complexity and app-provided NAL variability can create subtle mismatches; many array-backed structures rely on bounds assumptions from stream syntax.
- **Study notes:** DPB reuse/eviction and reference index mapping (`vlVaDpbIndex`, `frame_idx` hash) are core areas for encode reference bugs; HRD/RC/temporal-layer params are spread across multiple handlers.

