# Research: sources/multimedia/ffmpeg/libavcodec/frame_thread_encoder.h

Source group: `group-023333-8516a35304e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/flicvideo.c`
- **Purpose:** Decoder for Autodesk Animator FLI/FLC-family bitstreams, outputting `MONOBLACK`, `PAL8`, `RGB555`, `RGB565`, or `BGR24` depending on header depth and quirks.
- **Important symbols/config:** `FlicDecodeContext`, chunk IDs (`FLI_BRUN`, `FLI_DELTA`, `FLI_COPY`, `FLI_DTA_*`), type codes (`0xAF11/AF12/AF44/AF13`), pointer guards `check_pixel_ptr` + `CHECK_*` macros, `flic_decode_frame_*BPP` specializations.
- **Dependencies/integration:** Uses FFmpeg buffer lifecycle (`ff_reget_buffer`, `av_frame_ref`), bytestream reader API, palette side-data plane (`frame->data[1]`), and is registered as `ff_flic_decoder`.
- **Risks/study notes:** Heavy legacy-format edge handling (Magic Carpet headers, FLX depth mismatch, malformed chunk sizes); many “break and continue” over partial chunks, so fuzzing malformed packets is important; strict pointer arithmetic defenses are central to safety.

## FILE: `sources/multimedia/ffmpeg/libavcodec/float2half.c`
- **Purpose:** Thin wrapper that compiles `libavutil/float2half.c` into `libavcodec`.
- **Important symbols/config:** Only an include; no local symbols.
- **Dependencies/integration:** Depends entirely on libavutil implementation details and build/link behavior.
- **Risks/study notes:** Duplication-through-include can obscure symbol ownership during refactors; check for ODR/build-system expectations before touching.

## FILE: `sources/multimedia/ffmpeg/libavcodec/float_scalarproduct.c`
- **Purpose:** Thin wrapper compiling `libavutil/float_scalarproduct.c` into `libavcodec`.
- **Important symbols/config:** Include-only translation unit.
- **Dependencies/integration:** Inherits behavior from libavutil scalar-product code.
- **Risks/study notes:** Same maintenance concern as `float2half.c`: changes belong in libavutil source, not here.

## FILE: `sources/multimedia/ffmpeg/libavcodec/flvdec.c`
- **Purpose:** FLV1/Sorenson Spark picture-header parsing for H.263 decode path.
- **Important symbols/config:** `ff_flv_decode_picture_header`, picture-size format switch (coded presets and explicit sizes), droppable frame logic, `ehc_mode` SAR tweak.
- **Dependencies/integration:** Operates on `H263DecContext` bitstream reader; codec entry `ff_flv_decoder` delegates frame decode to shared H.263/MPEG video code.
- **Risks/study notes:** Header parser is strict on start code and format; wrong width/height or malformed optional bits fail early. Good place to inspect when FLV1 streams fail before macroblock decode.

## FILE: `sources/multimedia/ffmpeg/libavcodec/flvdec.h`
- **Purpose:** Public internal declaration for FLV picture header parser.
- **Important symbols/config:** Forward decl `struct H263DecContext`; `ff_flv_decode_picture_header`.
- **Dependencies/integration:** Included by H.263-related decode modules.
- **Risks/study notes:** Minimal, but signature stability matters across decoder modules.

## FILE: `sources/multimedia/ffmpeg/libavcodec/flvenc.c`
- **Purpose:** Writes FLV1/Sorenson Spark picture headers for encoder path.
- **Important symbols/config:** `ff_flv_encode_picture_header`, dimension-to-format mapping, temporal reference derivation from `picture_number` and `time_base`, deblocking flag always set.
- **Dependencies/integration:** Uses `put_bits`; codec entry `ff_flv_encoder` uses generic MPEG video encode callback.
- **Risks/study notes:** Commented `FIXME` on timestamp calculation signals known approximation; interoperability sensitive to header fields and size-code mapping.

## FILE: `sources/multimedia/ffmpeg/libavcodec/flvenc.h`
- **Purpose:** Internal header for FLV header writer.
- **Important symbols/config:** `MPVMainEncContext` typedef and `ff_flv_encode_picture_header`.
- **Dependencies/integration:** Shared with MPEG video encoder internals.
- **Risks/study notes:** Very small API surface; downstream compile break risk if context type or function signature changes.

## FILE: `sources/multimedia/ffmpeg/libavcodec/fmtconvert.c`
- **Purpose:** Core format-conversion helpers for audio paths, with runtime CPU-specific overrides.
- **Important symbols/config:** `FmtConvertContext` init assigns C fallbacks `int32_to_float_fmul_scalar_c` and `int32_to_float_fmul_array8_c`, then architecture hooks.
- **Dependencies/integration:** Depends on `config.h` architecture flags and per-arch init functions (`*_x86`, `*_arm`, etc.).
- **Risks/study notes:** Callers must honor documented alignment/length constraints (multiple of 8, 16-byte align); mismatched assumptions can silently degrade performance or correctness on SIMD paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/fmtconvert.h`
- **Purpose:** Declares conversion context and function-pointer contract.
- **Important symbols/config:** `FmtConvertContext` with scalar and per-8-multiplier conversion callbacks; arch init declarations.
- **Dependencies/integration:** Used by codec/audio DSP code that wants architecture-tuned conversion primitives.
- **Risks/study notes:** Header comments define ABI-like behavioral constraints; worth treating as contract for all optimized backends.

## FILE: `sources/multimedia/ffmpeg/libavcodec/fmvc.c`
- **Purpose:** Decoder for FM Screen Capture Codec (keyframes + blockwise XOR interframes).
- **Important symbols/config:** `FMVCContext`, `InterBlock` geometry (`84x112` base), `decode_type1/2` LZ-style decompressors, per-block `xor` application logic.
- **Dependencies/integration:** Uses bytestream APIs, frame buffer allocation, codec registration `ff_fmvc_decoder`; stores full reconstructed frame in private buffer for P-frames.
- **Risks/study notes:** Complex back-reference arithmetic in type1/type2 decode is sensitive to bounds and bitstream sanity; interframe path validates block sizes but still deserves fuzz attention for offset/size corner cases.

## FILE: `sources/multimedia/ffmpeg/libavcodec/frame_thread_encoder.c`
- **Purpose:** Generic frame-threading engine for software encoders using worker threads and a ring of in/out tasks.
- **Important symbols/config:** `ThreadContext`, `Task`, `MAX_THREADS`, `BUFFER_SIZE`, worker loop around `ff_encode_encode_cb`, init/free/send-receive APIs.
- **Dependencies/integration:** Tightly coupled to `AVCodecContext` internals, pthread wrappers, codec parameter copy/open routines, and encoder callback plumbing.
- **Risks/study notes:** Concurrency correctness depends on mutex/cond discipline and index arithmetic; special-case thread-count forcing for MJPEG/Huffyuv avoids known quality/determinism issues. Hardware encoders intentionally unsupported.

## FILE: `sources/multimedia/ffmpeg/libavcodec/frame_thread_encoder.h`
- **Purpose:** Declares frame-thread encoder lifecycle and encode API.
- **Important symbols/config:** `ff_frame_thread_encoder_init/free`, `ff_thread_video_encode_frame`.
- **Dependencies/integration:** Called by generic encode path when frame threading is enabled.
- **Risks/study notes:** Contract expects software codecs with frame-thread capability; misuse with unsupported codec classes can fail at runtime.

## FILE: `sources/multimedia/ffmpeg/libavcodec/fraps.c`
- **Purpose:** Decoder for Fraps `FPS1` variants (versions 0–5), including packed YUV, BGR24, palette, and Huffman-compressed planes.
- **Important symbols/config:** `FrapsContext`, `fraps2_decode_plane`, Huffman build (`ff_huff_build_tree`), version-dependent frame size and pixel format handling.
- **Dependencies/integration:** Uses bitstream reader, VLC/Huffman helpers, byte-swap DSP, threaded buffer acquisition; registered as `ff_fraps_decoder`.
- **Risks/study notes:** Many format branches with strict packet-size expectations; version and skip-frame flags are easy failure points. Plane offset validation is a key safety gate for v2+.

## FILE: `sources/multimedia/ffmpeg/libavcodec/frwu.c`
- **Purpose:** Decoder for Forward Uncompressed (`FRW1`) interlaced UYVY422 payloads.
- **Important symbols/config:** `FRWUContext` with option `change_field_order`; per-field payload parsing and line weaving.
- **Dependencies/integration:** AVOptions (`priv_class`), bytestream helpers, standard decode buffer API.
- **Risks/study notes:** Requires even width and sufficient per-field payload; field-order rewrite path has delicate line-pointer logic, so off-by-one regressions are a maintenance risk.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ftr.c`
- **Purpose:** FTR Voice decoder that demuxes multiple ADTS AAC substreams and reassembles multichannel planar output.
- **Important symbols/config:** `FTRContext` holds up to 64 AAC decoder contexts; `ftr_decode_frame` parses ADTS headers, decodes per-channel packets, copies planes into output.
- **Dependencies/integration:** Depends on internal AAC decoder availability, ADTS parser (`ff_adts_header_parse`), packet/frame buffer APIs, and channel-layout metadata.
- **Risks/study notes:** Assumes consistent sample rate/sample count/sample format across all embedded AAC streams; malformed channel packing or ADTS sizes fail hard.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ftr_parser.c`
- **Purpose:** Parser that splits raw FTR payload into complete codec frames by aggregating ADTS units until channel count is satisfied.
- **Important symbols/config:** `FTRParseContext` (`skip`, `split`, `frame_index`), `ftr_parse`, ADTS header sniff with rolling `state64`.
- **Dependencies/integration:** Uses parser framework (`ParseContext`, `ff_combine_frame`), ADTS parser helpers, MPEG-4 channel table.
- **Risks/study notes:** Parser state machine is byte-stream driven; bad ADTS sync/length can desynchronize split logic. Crucial for robust streaming input boundaries.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g2meet.c`
- **Purpose:** Decoder for Go2Meeting/Go2Webinar screen video with tiled updates, hybrid compression (ePIC+JPEG or Kempf+JPEG), and cursor overlay.
- **Important symbols/config:** Large `G2MContext`; chunk protocol (`DISPLAY_INFO`, `TILE_DATA`, `CURSOR_*`), JPEG mini-decoder (`JPGContext`), ePIC entropy/prediction structures and cache, zlib-based Kempf path.
- **Dependencies/integration:** Uses zlib, FFmpeg VLC/IDCT/block DSP, ELS decoder, bytestream parsing, dynamic tile/frame buffers; codec `ff_g2m_decoder`.
- **Risks/study notes:** Very high complexity and attack surface: multiple entropy coders, custom predictors, many allocations/resizes, and chunked state transitions. Header/tile bounds checks are extensive and should be preserved when refactoring.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g722.c`
- **Purpose:** Shared G.722 ADPCM core math/tables for encoder and decoder predictor updates.
- **Important symbols/config:** Quantization tables, `do_adaptive_prediction`, `ff_g722_update_low_predictor`, `ff_g722_update_high_predictor`, logarithmic scale adaptation.
- **Dependencies/integration:** Consumed by both `g722dec.c` and `g722enc.c`; relies on `mathops` clipping/multiplication behavior.
- **Risks/study notes:** Bit-exact behavior is critical (ITU compliance); seemingly minor arithmetic/order changes can break conformance.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g722.h`
- **Purpose:** Shared state definitions and public internal interfaces for G.722 codec modules.
- **Important symbols/config:** `G722Context`, nested `G722Band`, trellis node/path structs, quant table externs, predictor update prototypes.
- **Dependencies/integration:** Used by G.722 encoder/decoder and DSP init.
- **Risks/study notes:** State layout is performance- and correctness-sensitive; trellis memory fields are optional and tied to encoder config.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g722dec.c`
- **Purpose:** G.722 ADPCM decoder (mono, 16 kHz default), producing `s16` PCM with QMF synthesis.
- **Important symbols/config:** AVOption `bits_per_codeword` (6/7/8 via skip bits), `g722_decode_frame`, per-byte split into low/high subband codes and predictor updates.
- **Dependencies/integration:** Uses core predictor code from `g722.c` and `G722DSPContext::apply_qmf`.
- **Risks/study notes:** Correct skip-bit handling for 56/48 kbps modes is essential; buffer history compaction (`memmove` when ring fills) is a subtle stateful behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g722dsp.c`
- **Purpose:** QMF synthesis implementation and architecture dispatch for G.722.
- **Important symbols/config:** `g722_apply_qmf` (12-tap coefficient sequence), `ff_g722dsp_init` with arch overrides.
- **Dependencies/integration:** Called by both G.722 encoder (analysis-like split usage) and decoder (synthesis output).
- **Risks/study notes:** Coefficient ordering and fixed-point macro semantics (`MUL16`, `MAC16`) must stay consistent with ITU model and optimized backends.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g722dsp.h`
- **Purpose:** Declares DSP function table for G.722 QMF operations.
- **Important symbols/config:** `G722DSPContext` with `apply_qmf`; per-arch init declarations.
- **Dependencies/integration:** Shared include for G.722 codec modules and arch-specific DSP files.
- **Risks/study notes:** Small interface but high impact; optimized implementations must match C reference exactly.

## FILE: `sources/multimedia/ffmpeg/libavcodec/g722enc.c`
- **Purpose:** G.722 ADPCM encoder with optional trellis search for quality improvements.
- **Important symbols/config:** `g722_encode_init/close/frame`, `encode_low/high`, `encode_byte`, `g722_encode_trellis` (frontier-based path search), frame-size and trellis bounds (`MAX_FRAME_SIZE`, `MAX_TRELLIS`).
- **Dependencies/integration:** Uses shared predictor core/tables and G722 DSP QMF; codec entry `ff_adpcm_g722_encoder`.
- **Risks/study notes:** Trellis path memory and SSD accumulation are carefully bounded against overflow; computational cost grows quickly with trellis depth, so config limits are protective and intentional.

