# Research: sources/multimedia/ffmpeg/libavcodec/vaapi_encode_mpeg2.c

Source group: `group-023388-6f2474a27337`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_av1.c`
- **Purpose:** VAAPI AV1 encoder backend: builds AV1 OBUs (sequence/frame/metadata), fills VA `VAEnc*AV1` parameter buffers, and wires codec options into FFmpeg’s generic VAAPI encode pipeline.
- **Important symbols/config:**
  - `VAAPIEncodeAV1Context`, `VAAPIEncodeAV1Picture` hold codec state, tile layout, quant state, and per-picture reference slot data.
  - `vaapi_encode_av1_set_tile()` computes legal tile cols/rows and validates against AV1 limits + driver `VAConfigAttribEncAV1Ext2`.
  - `vaapi_encode_av1_trace_write_log()` captures bit offsets (`qindex_offset`, loop filter, CDEF) used by non-CQP rate control.
  - Options: `profile`, `tier`, `level`, `tiles`, `tile_groups`.
- **Dependencies:** `va_enc_av1.h`, `cbs_av1`, `av1_levels.h`, `vaapi_encode.h`, mastering/content-light side data APIs.
- **Integration role:** Registers `ff_av1_vaapi_encoder`; callback table (`VAAPIEncodeType`) provides init/configure, header writers, sequence/picture/slice param init, and metadata header emission.
- **Risks:**
  - Tile derivation and driver-cap checks are complex; misconfiguration failures are likely if user-specified tiles are out-of-range.
  - Level guess uses `framerate = avctx->framerate.num / avctx->framerate.den` (integer division before float assignment), which can under-estimate fractional frame rates.
  - Heavy reliance on `MAX_PARAM_BUFFER_SIZE` and CBS packing correctness for header size/bounds.
- **Study notes:** Follow call path `init -> configure -> set_tile -> init_sequence_params -> init_picture_params`; trace how per-picture slot/reference mapping drives `ref_frame_idx` and VA reference surfaces.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_h264.c`
- **Purpose:** VAAPI H.264 encoder implementation with SPS/PPS/slice header generation, reference-list handling, and optional AUD/SEI insertion.
- **Important symbols/config:**
  - `VAAPIEncodeH264Context` stores user opts (`qp`, `quality`, `coder`, `aud`, `sei`, `profile`, `level`) and CBS/NAL state.
  - `SEI_*` flags control identifier/timing/recovery/A53 CC messages.
  - `vaapi_encode_h264_default_ref_pic_list()` + slice RPLM logic build/adjust RefPicList0/1.
  - CQP mapping: `fixed_qp_idr/p/b` from `rc_quality` + qfactor/qoffset.
- **Dependencies:** `cbs_h264`, `hw_base_encode_h264`, `h264_levels.h`, `atsc_a53.h`, VA H.264 headers.
- **Integration role:** Registers `ff_h264_vaapi_encoder`; uses generic VAAPI encode core, plus H.264-specific SPS/PPS/picture/slice/SEI callbacks.
- **Risks:**
  - Reference list modification and DPB discard/MMCO logic is intricate and sensitive to reorder edge cases.
  - Feature behavior differs under `CONFIG_VAAPI_1` (legacy CBR SEI workaround path).
  - SEI timing is silently disabled when RC mode lacks HRD support.
- **Study notes:** Compare `init_picture_params` state derivation (frame_num/POC/delays) with `init_slice_params` RPLM/MMCO emission for correctness.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_h265.c`
- **Purpose:** VAAPI HEVC encoder backend: generates VPS/SPS/PPS/slice headers, manages references/RPS, and emits HDR/A53 SEI.
- **Important symbols/config:**
  - `VAAPIEncodeH265Context` includes queried VA feature/block-size caps (`va_features`, `va_bs`, `ctu_size`, `min_cb_size`) and HEVC unit writer state.
  - `vaapi_encode_h265_get_encoder_caps()` queries `VAConfigAttribEncHEVCFeatures`/`BlockSizes`, sets alignment and slice block size.
  - `unit_opts` propagates tiles/slices/RC and is passed to `ff_hw_base_encode_init_params_h265()`.
  - Options: `qp`, `aud`, `profile`, `tier`, `level`, `sei`, `tiles`.
- **Dependencies:** `cbs_h265`, `hw_base_encode_h265`, `h265_profile_level.h`, `atsc_a53.h`, mastering/content-light metadata APIs.
- **Integration role:** Registers `ff_hevc_vaapi_encoder`; plugs into generic VAAPI encode callbacks for sequence/picture/slice and extra SEI headers.
- **Risks:**
  - Likely bug: `vaapi_encode_h265_write_extra_header()` passes `&priv->aud` to `vaapi_encode_h265_add_nal()`; expected NAL object is likely `&priv->raw_aud`.
  - Possible tile copy mismatch: `memcpy(unit_opts.col_width, ctx->col_width, ctx->tile_rows * ...)` and `row_height` uses `tile_cols`; dimensions appear swapped.
  - VA version capability branching can change behavior materially across drivers.
- **Study notes:** Validate AUD/SEI path and tile dimension copies first; then trace RPS construction in `init_slice_params()` for P/B/GPB flows.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_mjpeg.c`
- **Purpose:** VAAPI MJPEG encoder: constructs JPEG headers (APP0/DQT/SOF0/DHT/SOS), quant/Huffman tables, and VA JPEG picture/slice params.
- **Important symbols/config:**
  - `VAAPIEncodeMJPEGContext` options: `jfif`, `huffman`; derived `quality` scaling.
  - Standard luminance/chrominance quant tables are scaled by quality (1–100).
  - `write_extra_buffer()` emits `VAQMatrixBufferJPEG` and `VAHuffmanTableBufferJPEGBaseline`.
- **Dependencies:** `cbs_jpeg`, `jpegtables.h`, `mjpeg.h`, VA JPEG encode headers.
- **Integration role:** Registers `ff_mjpeg_vaapi_encoder`; uses raw-data packed header path for JPEG image header, plus extra VA buffers for quant/Huffman.
- **Risks:**
  - Driver capability hack remaps RAW_DATA packed-header support to SLICE; fragile across nonstandard drivers.
  - Quality outside 1..100 hard-fails config.
  - Assumes driver “quality=50 means identity” for provided quant matrices.
- **Study notes:** Track marker ordering in `write_image_header()` and confirm EOI stripping (`frag->data_size - 2`) expectations with downstream bitstream muxing.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_mpeg2.c`
- **Purpose:** VAAPI MPEG-2 encoder: writes sequence/GOP/picture headers, fills MPEG-2 VA sequence/picture/slice parameter buffers, and manages per-type quant.
- **Important symbols/config:**
  - Context stores `quant_i/p/b`, VBV/bitrate, frame-rate mapping, motion-vector `f_code`.
  - `init_sequence_params()` synthesizes sequence + extensions + GOP defaults and mirrors to VA buffers.
  - Options expose `profile` and `level`; level drives `f_code` ranges.
- **Dependencies:** `cbs_mpeg2`, `mpeg12.h`, VA MPEG-2 encode headers.
- **Integration role:** Registers `ff_mpeg2_vaapi_encoder`; uses packed sequence and picture headers (no extra metadata path).
- **Risks:**
  - `vaapi_encode_mpeg2_write_sequence_header()` returns `0` even on failure path (drops `err`), masking header generation errors.
  - Picture-header defaults set `forward_f_code` twice (second write likely intended for backward code), worth audit.
  - Level validity is mandatory; unknown level aborts init.
- **Study notes:** Verify error propagation and `f_code` assignment first; then validate VA/bitstream header field consistency.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_vp8.c`
- **Purpose:** Minimal VAAPI VP8 encoder implementation (sequence/picture params + quant matrix buffer).
- **Important symbols/config:**
  - Options: `loop_filter_level`, `loop_filter_sharpness`.
  - Derived quant indices: `q_index_i`, `q_index_p`.
  - `write_quant_table()` emits `VAQMatrixBufferVP8` per picture type.
- **Dependencies:** VA VP8 encode headers, generic `vaapi_encode.h`.
- **Integration role:** Registers `ff_vp8_vaapi_encoder`; no packed-header generation (driver expected to handle bitstream framing).
- **Risks:**
  - Limited model (I/P only; no B path).
  - Metadata/header extensibility is intentionally absent.
- **Study notes:** Useful baseline for understanding simpler VAAPI encode integration without CBS/header packing complexity.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_encode_vp9.c`
- **Purpose:** VAAPI VP9 encoder implementation with reference-slot management, quant/filter setup, and sequence/picture VA params.
- **Important symbols/config:**
  - `VAAPIEncodeVP9Picture.slot` tracks reference slot placement.
  - Auto tile-column log2 based on `VP9_MAX_TILE_WIDTH` (4096) and frame width.
  - Derived quants: `q_idx_idr/p/b`; options for loop filter level/sharpness.
- **Dependencies:** VA VP9 encode headers, generic VAAPI encode framework.
- **Integration role:** Registers `ff_vp9_vaapi_encoder`; no packed headers requested.
- **Risks:**
  - Slot/refresh logic for hierarchical B frames is subtle; incorrect slot reuse can corrupt refs.
  - Tile policy is fixed heuristic (no explicit user tile control here).
- **Study notes:** Focus on `refresh_frame_flags` + `reference_frames[]` population across IDR/P/B transitions.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_h264.c`
- **Purpose:** H.264 VAAPI decode glue translating FFmpeg decoder state (SPS/PPS/slices/DPB/weights) into VAAPI decode parameter + slice buffers.
- **Important symbols/config:**
  - `fill_vaapi_pic()`, `fill_vaapi_ReferenceFrames()`, `fill_vaapi_RefPicList()` map FFmpeg refs to VA picture structs.
  - `dpb_add()` merges top/bottom field entries for same surface/ref identity.
  - `fill_vaapi_plain_pred_weight_table()` emits explicit inferred/default weights VA requires.
- **Dependencies:** `h264dec`, `h264_ps`, `vaapi_decode` helpers.
- **Integration role:** `FFHWAccel ff_h264_vaapi_hwaccel` (`start_frame`, `decode_slice`, `end_frame`) for hardware-accelerated decode path.
- **Risks:**
  - DPB overflow (`dpb_add` returns -1) aborts setup.
  - Heavy reliance on slice context 0 and correct parser state.
- **Study notes:** Decode flow is straightforward: start frame allocates pic/IQ buffers, each slice appends slice buffer, end frame issues decode.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_hevc.c`
- **Purpose:** HEVC VAAPI decode glue, including Main/RExt/SCC profile handling, reference/RPS mapping, scaling lists, and weighted prediction tables.
- **Important symbols/config:**
  - `VAAPIDecodePictureHEVC` caches full pic params + delayed last-slice param/buffer.
  - `fill_vaapi_reference_frames()` and `find_frame_rps_type()` classify refs into VA RPS flags.
  - `vaapi_hevc_decode_slice()` submits previous slice when next arrives; marks `LastSliceOfPic` in `end_frame`.
  - `ff_vaapi_parse_hevc_rext_scc_profile()` maps parsed HEVC profile descriptors to VA profiles.
- **Dependencies:** `va_dec_hevc.h`, `hevcdec`, `h265_profile_level`, `vaapi_hevc.h`.
- **Integration role:** `FFHWAccel ff_hevc_vaapi_hwaccel` for HEVC decode; supports VA version-gated extension structs.
- **Risks:**
  - Complex VA version/profile branches; unsupported RExt/SCC may fail unless profile mismatch is explicitly allowed.
  - Slice submission model depends on correct tracking of `last_buffer/last_size`.
- **Study notes:** Profile mapping and extension struct population are key for 4:2:2/4:4:4/SCC interoperability.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_hevc.h`
- **Purpose:** Public declaration for HEVC profile mapping helper used by VAAPI decode setup.
- **Important symbols/config:** `VAProfile ff_vaapi_parse_hevc_rext_scc_profile(AVCodecContext *avctx);`
- **Dependencies:** `va/va.h`, `avcodec.h`.
- **Integration role:** Header-level bridge between HEVC decoder internals and VA profile selection logic.
- **Risks:** Minimal; correctness depends on implementation in `vaapi_hevc.c`.
- **Study notes:** Keep synchronized with any new VA HEVC profile enums.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_mjpeg.c`
- **Purpose:** MJPEG VAAPI decode glue: emits JPEG picture params, Huffman/quant tables, and slice parameters to hardware decoder.
- **Important symbols/config:**
  - `vaapi_mjpeg_start_frame()` fills `VAPictureParameterBufferJPEGBaseline`.
  - `vaapi_mjpeg_decode_slice()` builds `VAHuffmanTableBufferJPEGBaseline`, `VAIQMatrixBufferJPEGBaseline`, and slice buffer from parser state.
- **Dependencies:** `mjpegdec.h`, `vaapi_decode.h`, VA JPEG decode headers.
- **Integration role:** `FFHWAccel ff_mjpeg_vaapi_hwaccel` hooks start/slice/end decode lifecycle.
- **Risks:**
  - Assumes parser-provided Huffman/quant arrays are valid baseline-compatible sizes.
  - Any malformed parser state leads to buffer setup failure/cancel.
- **Study notes:** Good reference for codecs where tables are provided per-scan and pushed as separate VA param buffers.

---

### FILE: `sources/multimedia/ffmpeg/libavcodec/vaapi_mpeg2.c`
- **Purpose:** MPEG-2 VAAPI decode glue: maps MPEG decoder state to VA picture/IQ/slice params and submits slices.
- **Important symbols/config:**
  - Helpers `mpeg2_get_f_code()` and `mpeg2_get_is_frame_start()` reconstruct VA-required flags.
  - `vaapi_mpeg2_decode_slice()` parses slice header bits to compute `macroblock_offset`/quantiser flags.
- **Dependencies:** `mpegvideo`, `mpegvideodec`, `mpegutils`, `vaapi_decode`.
- **Integration role:** `FFHWAccel ff_mpeg2_vaapi_hwaccel` decode lifecycle implementation.
- **Risks:**
  - Manual bit parsing in `decode_slice()` can reject malformed slices early (`AVERROR_INVALIDDATA`).
  - Reference surface selection depends on valid `last_pic`/`next_pic` availability for P/B pictures.
- **Study notes:** Useful example of hardware slice param extraction that still requires minimal bitstream parsing on CPU.

