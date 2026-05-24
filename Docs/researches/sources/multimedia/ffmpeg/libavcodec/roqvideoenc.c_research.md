# Research: sources/multimedia/ffmpeg/libavcodec/roqvideoenc.c

Source group: `group-023373-560859872fbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/rka.c`
- **Purpose:** Software decoder for RKA (RK Audio), supporting 8-bit unsigned and 16-bit signed planar output, mono/stereo, optional stereo correlation reconstruction.
- **Important symbols/config:** `RKAContext`, `ChContext`, `AdaptiveModel`, `Model64`, `ACoder`; frame sizing from extradata (`channels`, `bps`, `qfactor`, correlated flag), arithmetic coder routines (`ac_decode_bool`, `ac_get_freq`, `ac_update`), adaptive coefficient/filter decoding.
- **Dependencies:** FFmpeg core decode APIs (`ff_get_buffer`, codec callbacks), `bytestream2`, `av_clip`, channel layout utils, memory allocators.
- **Integration role:** Registers `ff_rka_decoder`; does per-packet channel state init, decodes predictive/filter-coded sample deltas, writes planar PCM, handles correlated stereo transform.
- **Risks/study notes:** Many custom entropy/model paths; malformed input can trigger early `AVERROR_INVALIDDATA`. Large fixed channel buffers and many model updates are correctness-sensitive; good fuzz target around arithmetic coder normalization and filter coefficient paths.

## `sources/multimedia/ffmpeg/libavcodec/rkmppdec.c`
- **Purpose:** Hardware-accelerated Rockchip MPP video decoder wrapper (H.264/HEVC/VP8/VP9) outputting DRM PRIME frames.
- **Important symbols/config:** `RKMPPDecoder`, `RKMPPDecodeContext`; timeout and queue tuning via `RECEIVE_FRAME_TIMEOUT`, `FRAMEGROUP_MAX_FRAMES`, `INPUT_MAX_PACKETS`; MPP control calls for blocking mode, buffer group, info-change handling.
- **Dependencies:** Rockchip MPP (`rk_mpi.h`, `mpp_buffer`), DRM FourCC, FFmpeg hwdevice/hwframes DRM contexts, refstruct lifetime helpers.
- **Integration role:** `send_packet`/`receive_frame` bridge between FFmpeg packet flow and MPP queues; wraps MPP buffers into `AVDRMFrameDescriptor` with release callbacks tied to decoder lifetime.
- **Risks/study notes:** Thread-safety explicitly limited (`FF_CODEC_CAP_NOT_INIT_THREADSAFE`). Correct handling of info-change/EAGAIN/EOS is critical; frame descriptor lifetime/refstruct ownership is a key maintenance hotspot.

## `sources/multimedia/ffmpeg/libavcodec/rkmppenc.c`
- **Purpose:** Rockchip MPP hardware video encoder (H.264/HEVC), supporting DRM PRIME and software NV12/YUV420P input.
- **Important symbols/config:** `RKMPPEncoderContext`; rate-control option `rc` (`vbr/cbr/avbr`); stride alignment (`RKMPP_ALIGN_SIZE`), header mode/global extradata export, packet PTS/DTS mapping.
- **Dependencies:** Rockchip MPP encode APIs/config keys (`prep:*`, `rc:*`), FFmpeg encode pipeline, DRM hwframe descriptor parsing.
- **Integration role:** Configures MPP encoder from `AVCodecContext`, imports hardware buffers or stages software frames into MPP buffer group, pulls encoded packets and maps metadata to `AVPacket`.
- **Risks/study notes:** Dynamic stride reconfiguration on DRM input can fail mid-stream; DTS workaround noted in code; flush/eof loop logic in `rkmpp_receive` should be regression-tested for dead-loop/EOF behavior.

## `sources/multimedia/ffmpeg/libavcodec/rl.c`
- **Purpose:** Generic run-level table initialization helpers used by multiple codecs.
- **Important symbols/config:** `ff_rl_init_level_run`, `ff_rl_init`, `ff_rl_init_vlc`; computes `max_level`, `max_run`, `index_run`; builds quantized RL VLC decode tables (`rl_vlc[32]`).
- **Dependencies:** `vlc` table builders (`ff_vlc_init_table_sparse`), `RLTable` structure from `rl.h`.
- **Integration role:** Shared utility module for codecs using MPEG-style run/level coding.
- **Risks/study notes:** Assumes caller-provided static buffers are correctly sized and zero-initialized lifecycle is respected; misuse can corrupt table state.

## `sources/multimedia/ffmpeg/libavcodec/rl.h`
- **Purpose:** Public header for run-level table support.
- **Important symbols/config:** `RLTable`, constants `MAX_RUN/MAX_LEVEL`, helper macros `VLC_INIT_RL`, `INIT_FIRST_VLC_RL`, inline `get_rl_index`.
- **Dependencies:** `vlc.h` and codec-side static storage.
- **Integration role:** Contract layer for codecs to initialize and query RL encoding/decoding tables.
- **Risks/study notes:** `get_rl_index` relies on valid pre-init data; macros allocate static storage, so linkage/use pattern matters.

## `sources/multimedia/ffmpeg/libavcodec/rl2.c`
- **Purpose:** Decoder for RL2 video (320x200 paletted RLE-like format with optional background frame).
- **Important symbols/config:** `Rl2Context` (`video_base`, palette, optional `back_frame`); `rl2_rle_decode` handles copy-from-background and literal/value runs.
- **Dependencies:** FFmpeg decode buffers, palette frame format (`AV_PIX_FMT_PAL8`), little/big-endian reads from extradata.
- **Integration role:** Parses extradata palette/background at init; decodes each packet into indexed pixels and attaches palette plane.
- **Risks/study notes:** Fixed-dimension assumptions; safety depends on careful pointer arithmetic in `rl2_rle_decode`; invalid `video_base`/extradata rejected.

## `sources/multimedia/ffmpeg/libavcodec/rle.c`
- **Purpose:** Generic row-level RLE encoder helper.
- **Important symbols/config:** `ff_rle_count_pixels` (chooses run vs raw span), `ff_rle_encode` (emits opcodes with caller-defined add/xor transforms).
- **Dependencies:** Minimal (`memcmp`, `FFMIN`).
- **Integration role:** Reused by specific legacy RLE codec encoders.
- **Risks/study notes:** Output bounds checks return `-1` on overflow; encoding efficiency depends on heuristic branch for `bpp==1`.

## `sources/multimedia/ffmpeg/libavcodec/rle.h`
- **Purpose:** API declarations for generic RLE helper functions.
- **Important symbols/config:** Function contracts for pixel counting and row encoding with customizable opcode transforms.
- **Dependencies:** None beyond stdint.
- **Integration role:** Shared header for encoders using `rle.c`.
- **Risks/study notes:** Caller must provide sufficient output size and correct `bpp`/width semantics.

## `sources/multimedia/ffmpeg/libavcodec/rnd_avg.h`
- **Purpose:** Inline helpers for per-byte rounded and non-rounded averages over packed 32/64-bit words.
- **Important symbols/config:** `rnd_avg32/64`, `no_rnd_avg32/64`, `BYTE_VEC32/64` masks.
- **Dependencies:** None beyond std types.
- **Integration role:** Low-level pixel/motion helper include used by performance-sensitive codec paths.
- **Risks/study notes:** Bitwise formulas assume lane-wise unsigned byte operations; safe only in that intended context.

## `sources/multimedia/ffmpeg/libavcodec/roqaudioenc.c`
- **Purpose:** Encoder for id RoQ DPCM audio (`roq_dpcm`).
- **Important symbols/config:** Fixed requirements: 22050 Hz, mono/stereo, `ROQ_FRAME_SIZE=735`; `dpcm_predict` uses sqrt quantization of deltas; startup buffering of first 8 frames.
- **Dependencies:** FFmpeg encode buffer APIs, `ff_sqrt`, bytestream writers.
- **Integration role:** Produces RoQ audio chunks with headers and DPCM bytes, including delayed initial packetization logic.
- **Risks/study notes:** Hard format constraints; predictor overflow handling uses decrement loop; startup buffering and PTS behavior should be validated in muxed streams.

## `sources/multimedia/ffmpeg/libavcodec/roqvideo.c`
- **Purpose:** Shared RoQ video block application/motion-copy helpers used by decoder and encoder.
- **Important symbols/config:** `ff_apply_vector_2x2`, `ff_apply_vector_4x4`, `ff_apply_motion_4x4/8x8`, internal boundary-checked `apply_motion_generic`.
- **Dependencies:** `RoqContext`, frame plane layouts.
- **Integration role:** Centralizes block reconstruction logic for RoQ codec family.
- **Risks/study notes:** Motion vectors out of bounds are logged and ignored; assumes valid YUVJ444P frame planes and matching strides.

## `sources/multimedia/ffmpeg/libavcodec/roqvideo.h`
- **Purpose:** Shared RoQ structures/constants/prototypes.
- **Important symbols/config:** `roq_cell`, `roq_qcell`, `motion_vect`, `RoqContext`; chunk IDs (`RoQ_QUAD_CODEBOOK`, `RoQ_QUAD_VQ`, etc.) and mode IDs.
- **Dependencies:** `AVFrame`.
- **Integration role:** Interface contract between RoQ encoder/decoder/common helpers.
- **Risks/study notes:** Context embeds codebooks with fixed sizes (256 entries each), which drive codec constraints.

## `sources/multimedia/ffmpeg/libavcodec/roqvideodec.c`
- **Purpose:** Decoder for id RoQ video bitstream.
- **Important symbols/config:** `roqvideo_decode_frame` chunk parser; codebook updates and VQ block traversal; uses 2-bit type spool (`MOT/FCC/SLD/CCC`) with nested subdivision.
- **Dependencies:** Shared `roqvideo` helpers, bytestream utilities, frame reget/copy APIs.
- **Integration role:** Maintains current/last reconstructed frames; decodes chunked frame payload into YUVJ444P output.
- **Risks/study notes:** Requires dimensions multiple of 16; many short-chunk early exits/logs; correctness depends on codebook chunk ordering before VQ data.

## `sources/multimedia/ffmpeg/libavcodec/roqvideoenc.c`
- **Purpose:** Encoder for id RoQ video with vector quantization + motion compensation.
- **Important symbols/config:** `RoqEncContext`; ELBG codebook generation (`avpriv_elbg_do`), motion search for 8x8/4x4, rate-distortion choice via `lambda`, optional `quake3_compat`.
- **Dependencies:** ELBG, motion helpers from `roqvideo.c`, FFmpeg encode/frame APIs.
- **Integration role:** Builds per-frame codebooks/chunks, selects coding mode per cel/subcel, reconstructs current frame while emitting stream.
- **Risks/study notes:** Complex RDO and remap pipeline; Quake3 chunk-size fallback mutates lambda and retries; multiple large buffers/motion maps increase memory pressure and bug surface.

## `sources/multimedia/ffmpeg/libavcodec/rpza.c`
- **Purpose:** Decoder for QuickTime RPZA video to `RGB555`.
- **Important symbols/config:** Opcode-driven 4x4 block decode (`skip`, `1-color`, `4-color interpolated`, `16-color raw`); `CHECK_BLOCK`/`ADVANCE_BLOCK` macros maintain block raster walk.
- **Dependencies:** bytestream helpers, reget-buffer path.
- **Integration role:** Parses RPZA chunk payload and reconstructs frame blocks into native-endian RGB555 buffer.
- **Risks/study notes:** Robustness relies on opcode/size checks; chunk-size mismatch only warns and continues; malformed opcodes can desync quickly.

## `sources/multimedia/ffmpeg/libavcodec/rpzaenc.c`
- **Purpose:** Encoder for QuickTime RPZA (`RGB555` input).
- **Important symbols/config:** Tunable thresholds (`skip_frame_thresh`, `start_one_color_thresh`, `continue_one_color_thresh`, `sixteen_color_thresh`); block classification pipeline (skip/one-color/four-color/sixteen-color).
- **Dependencies:** putbits writer, math helpers (`ff_sqrt`), frame history buffer.
- **Integration role:** Emits RPZA chunk stream with per-block mode decisions and updates internal previous-frame cache for inter-like skip behavior.
- **Risks/study notes:** Heuristic-heavy quality/compression tradeoffs; row-boundary handling for multi-block opcodes is fragile and noted by TODO comments.

## `sources/multimedia/ffmpeg/libavcodec/rscc.c`
- **Purpose:** Decoder for innoHeim/Rsupport screen capture codec (ISCC/RSCC), tiled lossless with optional deflate.
- **Important symbols/config:** `RsccContext` holds tile list/reference frame/inflate buffer; supports `PAL8`, `RGB555LE`, `BGR24`, `BGR0/BGRA` based on tag and bit depth.
- **Dependencies:** zlib `uncompress`, FFmpeg image utils, palette copy helper, tile-plane copy logic.
- **Integration role:** Parses tile metadata, optionally inflates tile map/pixel payload, patches changed tiles into reference frame, outputs P/I-like frames.
- **Risks/study notes:** Many size/bounds checks; partial-damage gating via `valid_pixels` + `discard_damaged_percentage`; compressed tile header edge cases are key fuzzing targets.

## `sources/multimedia/ffmpeg/libavcodec/rtjpeg.c`
- **Purpose:** RTJpeg intra-block decoder utilities (not full codec wrapper here), mainly YUV420 frame decode from custom coefficient coding.
- **Important symbols/config:** `get_block` (tiered 2/4/8-bit AC decode, aligned bitstream stages), `ff_rtjpeg_decode_frame_yuv420`, quant/scan initialization functions.
- **Dependencies:** bitreader, IDCT DSP (`idct_put`), zigzag permutation.
- **Integration role:** Shared decode core likely used by a container-specific RTJpeg decoder wrapper.
- **Risks/study notes:** Bit alignment and coefficient count handling are sensitive; partial blocks are left unchanged when “not coded”.

## `sources/multimedia/ffmpeg/libavcodec/rtjpeg.h`
- **Purpose:** RTJpeg context/API header.
- **Important symbols/config:** `RTJpegContext` fields for IDCT, scan, quant tables, aligned block buffer; constants `RTJPEG_HEADER_SIZE`, version.
- **Dependencies:** `IDCTDSPContext`, `AVFrame`.
- **Integration role:** Public interface for RTJpeg init/decode helpers.
- **Risks/study notes:** Caller must initialize with `ff_rtjpeg_init` before decode init to get proper permutation setup.

## `sources/multimedia/ffmpeg/libavcodec/rtv1.c`
- **Purpose:** Decoder for RTV1 (RivaTuner Video), DXT1-based block stream with run/special modes.
- **Important symbols/config:** Uses `TextureDSPContext` (`dxt1_block`) and custom `decode_rtv1` loop with run-length and raw 24-bit fallback mode.
- **Dependencies:** `texturedsp`, thread buffer API (`ff_thread_get_buffer`), bytestream.
- **Integration role:** Parses container frame header (`'DXT1'`, flags, dimensions), decodes into `BGR0`.
- **Risks/study notes:** Uses aligned coded dimensions but resets display dimensions; negative linesize decode from bottom-up, so stride/sign correctness matters.

## `sources/multimedia/ffmpeg/libavcodec/rv10.c`
- **Purpose:** Combined decoder implementation for RealVideo 1.0 (RV10) and 2.0 (RV20), built on H.263/MPEG video core.
- **Important symbols/config:** `RVDecContext`; custom DC VLC build/init (`rv10_init_static`, `ff_rv_decode_dc`), picture header parsers for RV10/RV20, slice packet handling, optional RPR resolution changes.
- **Dependencies:** Heavy use of H.263/MPEG internals (`ff_h263_decode_mb`, `ff_mpv_*`, error resilience), extradata parsing, thread-once VLC init.
- **Integration role:** Entrypoint codecs `ff_rv10_decoder` and `ff_rv20_decoder`; maps packetized RealVideo slices into macroblock decode flow and frame reordering.
- **Risks/study notes:** High-complexity legacy path; many format/version assumptions and conditional branches (B-frames, low-delay, RPR). Robust against many invalid states but still a critical fuzz/security surface.

## `sources/multimedia/ffmpeg/libavcodec/rv10dec.h`
- **Purpose:** Minimal header exposing RV DC decode helper.
- **Important symbols/config:** `ff_rv_decode_dc`.
- **Dependencies:** forward declaration of `H263DecContext`.
- **Integration role:** Shared declaration for RV10/RV20 decode components.
- **Risks/study notes:** Small surface; correctness bound to VLC tables built in `rv10.c`.

## `sources/multimedia/ffmpeg/libavcodec/rv10enc.c`
- **Purpose:** RV10 encoder frontend on top of generic MPEG video encoder core.
- **Important symbols/config:** `rv10_encode_picture_header`; init checks width/height multiple of 16 and macroblock count limits.
- **Dependencies:** `ff_mpv_encode_init`, putbits, MPV encoder context.
- **Integration role:** Registers `ff_rv10_encoder`, mainly customizes header writer.
- **Risks/study notes:** Limited feature set; refuses large macroblock counts and non-16-aligned geometry.

## `sources/multimedia/ffmpeg/libavcodec/rv20enc.c`
- **Purpose:** RV20 encoder frontend with RV20-specific picture header emission.
- **Important symbols/config:** `ff_rv20_encode_picture_header`; asserts several MPEG/H263 mode constraints and selects AIC/DC scale tables by picture type.
- **Dependencies:** MPV/H263 encode internals, putbits.
- **Integration role:** Registers `ff_rv20_encoder`; relies on shared `ff_mpv_encode_picture`.
- **Risks/study notes:** Contains “FIXME wrong” for picture number coding; correctness vs original Real encoder bitstream may diverge.

## `sources/multimedia/ffmpeg/libavcodec/rv20enc.h`
- **Purpose:** Header declaration for RV20 picture header encoder hook.
- **Important symbols/config:** `ff_rv20_encode_picture_header`.
- **Dependencies:** forward declaration of `MPVMainEncContext`.
- **Integration role:** Interface bridge between RV20 module and shared encoder code.
- **Risks/study notes:** No standalone logic.

## `sources/multimedia/ffmpeg/libavcodec/rv30.c`
- **Purpose:** RealVideo 3.0 decoder layer atop RV34 framework.
- **Important symbols/config:** RV30 slice header parser (`rv30_parse_slice_header`), intra type decoding (`rv30_decode_intra_types`), MB type mapping, custom weak loop filter.
- **Dependencies:** `rv34` core, Golomb reader, RV30 tables (`rv30data.h`), MPEG decode context.
- **Integration role:** Supplies RV30-specific callbacks/tables to generic RV34 decode engine; registers `ff_rv30_decoder`.
- **Risks/study notes:** RPR/extradata-driven resolution switching path is sensitive; filter/coefficient flags logic touches many MB edge conditions.

## `sources/multimedia/ffmpeg/libavcodec/rv30data.h`
- **Purpose:** Static data tables for RV30 decoding.
- **Important symbols/config:** `rv30_luma_dc_quant`, `rv30_itype_code`, `rv30_itype_from_context`, `rv30_loop_filt_lim`.
- **Dependencies:** Used directly by `rv30.c`.
- **Integration role:** Encodes prediction/context mappings and filter strength lookup for RV30 bitstream interpretation.
- **Risks/study notes:** Table integrity is critical; any mismatch with bitstream spec causes widespread decode corruption.

