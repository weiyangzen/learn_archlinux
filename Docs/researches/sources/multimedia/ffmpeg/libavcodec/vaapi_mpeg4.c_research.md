# Research: sources/multimedia/ffmpeg/libavcodec/vaapi_mpeg4.c

Source group: `group-023389-4b544a804caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vaapi_mpeg4.c`
- **Purpose:** VA-API hardware decode glue for MPEG-4 Part 2 and H.263; translates FFmpeg decoder state into VA picture/slice/IQ buffers.
- **Important symbols/config:** `mpeg4_get_intra_dc_vlc_thr()`, `vaapi_mpeg4_start_frame()`, `vaapi_mpeg4_decode_slice()`, `vaapi_mpeg4_end_frame()`, `ff_mpeg4_vaapi_hwaccel`, `ff_h263_vaapi_hwaccel`.
- **Dependencies:** `Mpeg4DecContext`/`MPVContext`/`H263DecContext`, VA structs (`VAPictureParameterBufferMPEG4`, `VAIQMatrixBufferMPEG4`, `VASliceParameterBufferMPEG4`), shared helpers in `vaapi_decode.h`.
- **Integration role:** Called by FFmpeg hwaccel framework per frame/slice; emits VA parameter buffers then issues decode on end frame.
- **Risks:** Assumes reference frames are valid when required by picture type; `vop_time_increment_resolution` uses `avctx->framerate.num` (stream metadata quality matters); mismatch in quant/matrix handling can cause subtle artifacts.
- **Study notes:** Good reference for older MPEG-style VA mapping, especially explicit zigzag-permuted IQ matrix upload.

## `sources/multimedia/ffmpeg/libavcodec/vaapi_vc1.c`
- **Purpose:** VA-API backend for VC-1/WMV3 decode, including advanced bitplane packaging and many syntax-element reconstructions.
- **Important symbols/config:** `vc1_get_*` helpers (`PTYPE`, `FPTYPE`, `MVMODE`, luma scale/shift, transform type), `vc1_has_*_bitplane()`, `vc1_pack_bitplanes()`, `vaapi_vc1_start_frame/decode_slice/end_frame`, `ff_wmv3_vaapi_hwaccel`, `ff_vc1_vaapi_hwaccel`.
- **Dependencies:** `VC1Context` + `MpegEncContext`, VA VC-1 picture/slice/bitplane buffers, FFmpeg memory and bitstream helpers.
- **Integration role:** Bridges parsed VC-1 software state to VA driver expectations, including packed nibble bitplane format and reference surface wiring.
- **Risks:** Bitplane presence/raw-flag logic must stay perfectly aligned with software parser semantics; marker stripping in `decode_slice` is codec-id dependent; interlace/path branching is error-prone.
- **Study notes:** Pair with `vc1.c` to understand where each VA field originates; this file is mostly “state projection” from parser state to hardware ABI.

## `sources/multimedia/ffmpeg/libavcodec/vaapi_vp8.c`
- **Purpose:** VA-API hardware decode adapter for VP8.
- **Important symbols/config:** `vaapi_vp8_start_frame()` (picture/probability/quant buffers), `vaapi_vp8_decode_slice()` (partition metadata + macroblock offset), `ff_vp8_vaapi_hwaccel`.
- **Dependencies:** `VP8Context`, VA VP8 buffer types (`VAPictureParameterBufferVP8`, `VAProbabilityDataBufferVP8`, `VAIQMatrixBufferVP8`, `VASliceParameterBufferVP8`), `vaapi_decode` helpers.
- **Integration role:** Converts VP8 entropy/probability/segmentation state captured by software parser into VA buffers before submitting compressed partitions.
- **Risks:** Header/partition offset math is delicate (`macroblock_offset`, `partition_size[0]`); incorrect segmentation-relative quant/filter math causes visible decode drift.
- **Study notes:** Useful example of codecs where hardware needs both frame header state and decoder probability tables each frame.

## `sources/multimedia/ffmpeg/libavcodec/vaapi_vp9.c`
- **Purpose:** VA-API backend for VP9 frame decode.
- **Important symbols/config:** `vaapi_vp9_start_frame()`, `vaapi_vp9_decode_slice()`, `vaapi_vp9_surface_id()`, `ff_vp9_vaapi_hwaccel`.
- **Dependencies:** `VP9SharedContext`, `AVPixFmtDescriptor` (for chroma subsampling flags), VA VP9 picture/slice structs and segment parameters.
- **Integration role:** Uploads VP9 frame header-derived fields (profile/bit depth/tiles/segmentation/ref frames) and per-segment quant/filter data to VA.
- **Risks:** Assumes `sw_pix_fmt` has valid descriptor; segmentation and ref-index/sign-bias mismatches can break prediction chain; relies on parser correctness for header sizes.
- **Study notes:** Cleaner than VC-1 path; a concise mapping from shared parser state to VA ABI.

## `sources/multimedia/ffmpeg/libavcodec/vaapi_vvc.c`
- **Purpose:** VA-API hardware decode path for VVC/H.266, including SPS/PPS/PH/slice and APS-derived side buffers.
- **Important symbols/config:** `VAAPIDecodePictureVVC` (adds persistent pic/slice params + `decode_issued`), `fill_vaapi_reference_frames()`, `get_ref_pic_index()`, `get_slice_data_byte_offset()`, `vaapi_vvc_start_frame/decode_slice/end_frame`, `ff_vvc_vaapi_hwaccel`.
- **Dependencies:** VVC parser structures (`VVCContext`, `VVCFrameContext`, raw H266 SPS/PPS/PH/SH/APS), VA VVC buffer types (`VAPictureParameterBufferVVC`, `VASubPicVVC`, `VAAlfDataVVC`, `VALmcsDataVVC`, `VAScalingListVVC`, `VASliceParameterBufferVVC`, etc.).
- **Integration role:** Serializes large amount of parsed syntax and per-APS data into multiple VA buffers before issuing decode; marks unresolved references via `VA_PICTURE_VVC_UNAVAILABLE_REFERENCE`.
- **Risks:** Very high complexity and many bounds-sensitive loops; `get_slice_data_byte_offset()` does byte-pattern scanning with emulation-byte skipping and is easy to get wrong/perf-heavy; state coupling to current FC index is fragile.
- **Study notes:** Central file for modern VVC hwaccel enablement; read alongside `vvc/dec.h` and VA VVC headers to verify one-to-one field mapping.

## `sources/multimedia/ffmpeg/libavcodec/vb.c`
- **Purpose:** Software decoder for Beam Software VB paletted video.
- **Important symbols/config:** `VBDecContext`, `VBFlags`, `vb_patterns`, `vb_decode_palette()`, `vb_decode_framedata()` (4x4 block opcodes), `decode_frame()`, `ff_vb_decoder`.
- **Dependencies:** bytestream2 APIs, palette handling (`AV_PIX_FMT_PAL8`), frame buffers from `ff_get_buffer()`.
- **Integration role:** Decodes custom block-delta stream against previous frame, updates palette chunk, outputs paletted frame data.
- **Risks:** `vb_decode_framedata()` return value is not checked in `decode_frame()`; malformed motion offsets rely on bounds checks and may degrade to zeroed blocks; chunk-size handling is permissive.
- **Study notes:** Core logic is opcode-driven 4x4 block reconstruction with optional global motion offset and pattern fills.

## `sources/multimedia/ffmpeg/libavcodec/vble.c`
- **Purpose:** Decoder for VBLE lossless codec (YUV420P, 8-bit) using entropy-coded residual lengths and median prediction.
- **Important symbols/config:** `VBLEContext`, `vble_unpack()` (reverse unary via LUT), `vble_restore_plane()` (median predictor via `LLVidDSP`), `vble_decode_frame()`, `ff_vble_decoder`.
- **Dependencies:** bitreader (`get_bits`), `lossless_videodsp`, threaded frame buffer API (`ff_thread_get_buffer`), `av_image_get_buffer_size`.
- **Integration role:** Parses per-sample code lengths, reconstructs signed residuals, then rebuilds planes with predictive decoding.
- **Risks:** Bitstream validity depends on tight `allbits` accounting; malformed streams can fail late during plane restore; no alternate pixel formats/bit depths.
- **Study notes:** Architecturally similar to classic predictive lossless codecs (residual decode + causal predictor).

## `sources/multimedia/ffmpeg/libavcodec/vbn.h`
- **Purpose:** Shared VBN format constants for encoder/decoder.
- **Important symbols/config:** `VBN_MAGIC`, version (`VBN_MAJOR=3`, `VBN_MINOR=4`), `VBN_HEADER_SIZE`, format IDs (`RAW/LZ/DXT1/DXT5`), compression IDs, pixel-format IDs.
- **Dependencies:** Included by `vbndec.c` and `vbnenc.c`.
- **Integration role:** Defines wire-level IDs used to validate headers and select coding paths.
- **Risks:** Hard-coded constants require strict sync with external VBN producers/consumers; unsupported enums trigger PATCHWELCOME paths.
- **Study notes:** Use as canonical mapping when inspecting packet headers or adding new VBN features.

## `sources/multimedia/ffmpeg/libavcodec/vbndec.c`
- **Purpose:** Decoder for Vizrt Binary Image (VBN), supporting raw RGB/RGBA and DXT1/DXT5 payloads.
- **Important symbols/config:** `VBNContext` with `TextureDSPContext`, `decompress()` (currently only `VBN_COMPRESSION_NONE`), `vbn_decode_frame()`, `ff_vbn_decoder`.
- **Dependencies:** `vbn.h`, `texturedsp` threaded decompression, bytestream2 parser, image helpers (`av_image_copy_plane`, dimension checks).
- **Integration role:** Validates VBN header/version, maps payload to FFmpeg pixel formats, optionally runs block texture decompression, outputs vertically flipped image.
- **Risks:** LZW-compressed VBN unsupported; strict version check may reject otherwise decodable variants; data-size and alignment validation are critical for DXT safety.
- **Study notes:** Decoder and encoder mirror each other closely; flip semantics are explicit (bottom-up storage).

## `sources/multimedia/ffmpeg/libavcodec/vbnenc.c`
- **Purpose:** Encoder for VBN format with selectable output format (`raw`, `dxt1`, `dxt5`).
- **Important symbols/config:** `VBNContext` (`format` option), `vbn_encode()`, AVOptions table (`format` default DXT5), `ff_vbn_encoder`.
- **Dependencies:** `texturedspenc` for DXT block compression, bytestream2 for header writing, image helpers for raw copy.
- **Integration role:** Writes VBN header + payload, performing optional threaded DXT compression from RGB(A) input frames.
- **Risks:** DXT paths require RGBA and dimensions multiple of 4; no payload compression mode beyond raw block data; header fields must remain decoder-compatible.
- **Study notes:** Good counterpart to `vbndec.c`; option surface is small and easy to extend if new VBN formats are added.

## `sources/multimedia/ffmpeg/libavcodec/vc1.c`
- **Purpose:** Core VC-1/WMV3 bitstream parsing and frame-header/bitplane decoding logic used by software decode and by hwaccel state exporters.
- **Important symbols/config:** `bitplane_decoding()` (+ `decode_rowskip/colskip`), `vop_dquant_decoding()`, `ff_vc1_decode_sequence_header()`, `decode_sequence_header_adv()`, `ff_vc1_decode_entry_point()`, `read_bfraction()`, `ff_vc1_parse_frame_header()` and `_adv()`, LUT macros (`INIT_LUT`, `rotate_luts`).
- **Dependencies:** `VC1Context`/`MpegEncContext`, VLC tables in `vc1data.h`/`wmv2data.h`, unary decoders, FFmpeg logging/dimension APIs.
- **Integration role:** Produces authoritative per-frame parser state (motion modes, quant, bitplanes, interlace flags, refs, transforms) consumed by decode and hwaccel backends (notably `vaapi_vc1.c`).
- **Risks:** Extremely branch-heavy parser with mixed error conventions (`-1` vs `AVERROR_*`); many unsupported features are logged but partially tolerated; bit-exact behavior is sensitive to small changes.
- **Study notes:** Treat as VC-1 control-plane source of truth; mapping this file’s fields to `VC1Context` is key to understanding both software and VAAPI paths.

## `sources/multimedia/ffmpeg/libavcodec/vc1.h`
- **Purpose:** VC-1/WMV3 decoder interface and state definition.
- **Important symbols/config:** Enums for quantization, MV modes, frame coding modes, bitplane imodes, and the large `VC1Context` struct; public function declarations (`ff_vc1_decode_sequence_header`, frame header parsers, init/decode helpers, MC/filter routines).
- **Dependencies:** `mpegvideo.h`, `get_bits.h`, `vc1_common.h`, `vc1dsp.h`, `intrax8.h`, `h264chroma.h`.
- **Integration role:** Shared contract across VC-1 parser/decoder modules and hwaccel shims; organizes both persistent sequence state and per-frame decode fields.
- **Risks:** Monolithic mutable context increases coupling and regression surface; many fields have profile-/mode-specific validity requirements not enforced by types.
- **Study notes:** Use this header as the field map when tracing any VC-1 behavior from parser (`vc1.c`) to execution paths (software MB decode or VAAPI export).

