# Research: sources/multimedia/ffmpeg/libavcodec/libwebpenc_animencoder.c

Source group: `group-023351-1c4157a8054b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libvpxenc.c`
- **Purpose:** FFmpeg wrapper for libvpx VP8/VP9 encoding, including alpha-plane dual-encoder mode, temporal layering, ROI, two-pass stats, and packet-side metadata propagation.
- **Important symbols/config:** `VPxContext`, `FrameListData`, `FrameData`; core lifecycle is `vpx_init()` → `vpx_encode()` → `vpx_free()`. Key controls include `codecctl_int()/codecctl_intp()`, `set_pix_fmt()`, `set_colorspace()`, `set_color_range()`, `set_temporal_layer_pattern()`, ROI helpers, and large `AVOption` tables (`vp8_options`/`vp9_options`).
- **Dependencies:** libvpx control API (`vpx_codec_control`, `vpx_codec_encode`, `vpx_codec_get_cx_data`) plus many FFmpeg internals (`AVFifo`, packet side data APIs, base64 for pass stats, profile/pixfmt utilities).
- **Integration role:** Registers `ff_libvpx_vp8_encoder` and `ff_libvpx_vp9_encoder`; maps FFmpeg generic rate-control/profile/color/timing settings and per-frame side data into libvpx-specific controls.
- **Risks:** Heavy compile-time feature branching by `CONFIG_LIBVPX_*`, `VPX_ENCODER_ABI_VERSION`, and control macros; timestamp/metadata sync depends on FIFO matching and frame-drop behavior; PSNR/SSE attachment assumes PSNR packet ordering; ROI only works under specific runtime constraints and newer libvpx.
- **Study notes:** Follow packet flow through `queue_frames()`/`storeframe()` and metadata flow through `frame_data_submit()/frame_data_apply()`; temporal layering dict parsing and SVC controls are the densest config paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libvvenc.c`
- **Purpose:** FFmpeg encoder wrapper for VVenC (H.266/VVC).
- **Important symbols/config:** `VVenCContext`; setup in `vvenc_init()`, encode in `vvenc_frame()`, cleanup in `vvenc_close()`. Key config helpers: `vvenc_set_framerate()`, `vvenc_set_color_format()`, `vvenc_parse_vvenc_params()`, `vvenc_set_rc_mode()`.
- **Dependencies:** VVenC public API (`vvenc_config`, encoder open/encode/headers/pass APIs), FFmpeg AVOption/AVCodec plumbing.
- **Integration role:** Exposes codec `ff_libvvenc_encoder` with options like `preset`, `qp`, `qpa`, `period`, `level`, `tier`, `passlogfile`, and free-form `vvenc-params`.
- **Risks:** Strict format support (`AV_PIX_FMT_YUV420P10` only); interlaced explicitly unsupported; two-pass requires bitrate and uses specific pass-log conventions; some behavior depends on VVenC version guards.
- **Study notes:** Check how HDR/VUI fields are derived from FFmpeg color metadata and when `m_colourDescriptionPresent` is set without HDR mode.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libwebpenc.c`
- **Purpose:** Still-image WebP encoder wrapper using libwebp `WebPEncode` API.
- **Important symbols/config:** Thin wrapper around common layer: `libwebp_encode_init()` and `libwebp_encode_frame()` call shared helpers, then run `WebPEncode` into `WebPMemoryWriter`.
- **Dependencies:** libwebp encode API and shared FFmpeg-side utilities in `libwebpenc_common.*`.
- **Integration role:** Registers `ff_libwebp_encoder`; handles one-frame-in/one-packet-out encoding path.
- **Risks:** Error-path ownership is split across libwebp ABI versions (`WebPMemoryWriterClear` vs `free`), so ABI mismatch can break cleanup behavior.
- **Study notes:** Most behavior is delegated; real logic is in `ff_libwebp_get_frame()` and shared options.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libwebpenc_animencoder.c`
- **Purpose:** Animated WebP wrapper using `WebPAnimEncoder`.
- **Important symbols/config:** `LibWebPAnimContext` stores encoder handle, first/end PTS, opaque forwarding state, and `done` flag; encode callback buffers frames until flush.
- **Dependencies:** libwebp mux/anim API (`WebPAnimEncoderAdd`, `WebPAnimEncoderAssemble`) plus shared conversion/config helpers.
- **Integration role:** Registers `ff_libwebp_anim_encoder`; frame calls enqueue animation frames, first flush assembles full bitstream packet, second flush signals completion.
- **Risks:** Output is delayed until flush (memory accumulation for long animations); timestamp conversion to milliseconds uses integer arithmetic; first-frame opaque forwarding only applies at assemble output.
- **Study notes:** This encoder is packetization-by-assembly, not streaming; timing and flush semantics are key for callers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libwebpenc_common.c`
- **Purpose:** Shared configuration and frame conversion logic for still and animated libwebp encoders.
- **Important symbols/config:** `ff_libwebp_defaults`, AVOptions (`lossless`, `preset`, `quality`, `cr_threshold`, `cr_size`), `ff_libwebp_encode_init_common()`, `ff_libwebp_get_frame()`, and error mapper `ff_libwebp_error_to_averror()`.
- **Dependencies:** libwebp config/picture APIs and FFmpeg frame allocation/copy utilities.
- **Integration role:** Centralizes quality/method/preset handling and input-plane adaptation for both WebP encoder frontends.
- **Risks:** Conditional replenishment path is complex (temporary frame conversion, block-wise SSE logic, alpha mask edits); legacy ABI compatibility branch references an older symbol name path, which is easy to regress in old-toolchain builds.
- **Study notes:** Focus on `ff_libwebp_get_frame()` branches by pixel format and `lossless`; this function determines conversion cost, warnings, and alpha handling behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libwebpenc_common.h`
- **Purpose:** Shared declarations/types for WebP encoder wrappers.
- **Important symbols/config:** `LibWebPContextCommon` (quality/lossless/preset/config/ref and CR fields), prototypes for `ff_libwebp_encode_init_common()` and `ff_libwebp_get_frame()`, exported option/class/default tables.
- **Dependencies:** libwebp `encode.h` and FFmpeg codec/frame/pixfmt headers.
- **Integration role:** Contract layer used by both `libwebpenc.c` and `libwebpenc_animencoder.c`.
- **Risks:** Shared state (`ref`, warning flags, config) means both frontends depend on consistent lifecycle and close behavior.
- **Study notes:** Read with `libwebpenc_common.c`; header itself is straightforward API surface.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libx264.c`
- **Purpose:** Full-featured FFmpeg wrapper for x264 (and x264rgb/x262 variants) with extensive option mapping and side-data integration.
- **Important symbols/config:** `X264Context`, `X264Opaque`; main path is `X264_init()` → `setup_frame()`/`X264_frame()` → `X264_close()` with `X264_flush()`. Key helpers: `reconfig_encoder()`, ROI and MB-info setup, extradata builders (`set_extradata()`, AVCC path), option parsers.
- **Dependencies:** x264 API plus FFmpeg SEI helpers (`atsc_a53`, `sei`), HDR metadata utilities, stereo3d/video-hint side data, packet stats and recon-frame hooks.
- **Integration role:** Registers `ff_libx264_encoder`, `ff_libx264rgb_encoder`, and `ff_libx262_encoder`; bridges FFmpeg generic controls and many x264-specific tuning knobs (`x264opts`, `x264-params`, AQ/psy/HRD, etc.).
- **Risks:** Large surface area and many runtime reconfig paths increase regression risk; behavior varies by `X264_BUILD`; reordered opaque ring-buffer logic is correctness-critical; ROI/MB-info side data paths allocate per-frame structures.
- **Study notes:** Trace metadata handling in `setup_frame()` (A53, ROI, SEI unregistered, video hint), then packet emission in `X264_frame()` and stats side-data emission.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libx265.c`
- **Purpose:** FFmpeg wrapper for libx265 HEVC with optional Dolby Vision and alpha-layer support (build-dependent).
- **Important symbols/config:** `libx265Context`, `ReorderedData`; init in `libx265_encode_init()`, encode in `libx265_encode_frame()`, cleanup in `libx265_encode_close()`. Helpers include ROI mapping, HDR mastering metadata conversion, and reordered opaque pool (`rd_get`/`rd_release`).
- **Dependencies:** x265 API (selected dynamically by bit depth), FFmpeg HDR/SEI helpers, Dolby Vision helpers (`dovi_rpu`), A53 CC and unregistered SEI paths.
- **Integration role:** Registers `ff_libx265_encoder`; maps FFmpeg options (`crf`, `qp`, `x265-params`, pass/stats, profile) and frame side data into x265 params/picture fields.
- **Risks:** Feature matrix depends heavily on `X265_BUILD` (DOVI, alpha, output API shape); ROI requires AQ mode; side-data-heavy path has multiple allocations per frame; profile/param parse failures are easy user-facing failure points.
- **Study notes:** Compare with `libx264.c` for similar concepts (ROI, opaque propagation, SEI), but x265 adds API-version conditionals and DOVI pipeline.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libxavs.c`
- **Purpose:** FFmpeg wrapper for legacy `xavs` (AVS) encoding.
- **Important symbols/config:** `XavsContext`; initialization in `XAVS_init()`, encode in `XAVS_frame()`, close in `XAVS_close()`. Includes manual NAL packing and explicit end-of-stream marker packet emission.
- **Dependencies:** xavs API and FFmpeg encode buffer/stat helpers.
- **Integration role:** Registers `ff_libxavs_encoder` and maps common RC/GOP/QP/thread options to xavs params.
- **Risks:** Older encoder integration style (manual DTS derivation via `pts_buffer`, custom EOS packet) is fragile; global-header path is effectively disabled; side-data integrations seen in newer wrappers are absent.
- **Study notes:** Good reference for older FFmpeg external-encoder wrappers and legacy DTS handling logic.

## FILE: `sources/multimedia/ffmpeg/libavcodec/libxavs2.c`
- **Purpose:** FFmpeg wrapper for `xavs2` (AVS2-P2) encoding.
- **Important symbols/config:** `XAVS2EContext`; option bridging via `xavs2_opt_set2` macro, init in `xavs2_init()`, frame encode in `xavs2_encode_frame()`, close in `xavs2_close()`.
- **Dependencies:** xavs2 dynamic API (`xavs2_api_get`, `opt_set2`, `encoder_get_buffer`, `encoder_encode`), plus MPEG frame-rate code helper.
- **Integration role:** Registers `ff_libxavs2_encoder`; translates FFmpeg settings and `xavs2-params` dict to string-based library options.
- **Risks:** String-based option setting downgrades many config errors to warnings; pixel-format exposure is narrow (`AV_PIX_FMT_YUV420P` in codec declaration) despite internal branches for 10-bit input; buffer lifecycle around early error paths deserves careful review.
- **Study notes:** This file is thin glue; most complexity is in API option names and value formatting rather than codec logic.

