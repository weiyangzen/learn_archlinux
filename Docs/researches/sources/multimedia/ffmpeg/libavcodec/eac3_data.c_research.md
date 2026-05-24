# Research: sources/multimedia/ffmpeg/libavcodec/eac3_data.c

Source group: `group-023328-65995b2dffb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/eac3_data.c`
- **Purpose:** Defines E-AC-3 spec-derived lookup tables used by decoder/encoder paths (quantization, mantissa VQ, exponent strategy, SPX attenuation).
- **Important symbols/config:** `ff_eac3_bits_vs_hebap`, `ff_eac3_gaq_remap_*`, `vq_hebap1..7`, `ff_eac3_mantissa_vq`, `ff_eac3_frm_expstr`, `ff_eac3_spx_atten_tab`.
- **Dependencies:** `eac3_data.h`, `ac3defs.h` constants like `EXP_D15/25/45`, `EXP_REUSE`.
- **Integration role:** Central immutable data source for E-AC-3 transform coeff decode/encode strategy selection and spectral extension filtering.
- **Risks:** Heavy index coupling to bitstream-parsed values; any caller bounds bug can become OOB read. Large static tables also increase binary size/cache pressure.
- **Study notes:** Verify caller index ranges (`hebap`, `spx_atten_code`, frame exp strategy index) against table dimensions.

## `sources/multimedia/ffmpeg/libavcodec/eac3_data.h`
- **Purpose:** Public declarations for E-AC-3 tables.
- **Important symbols/config:** extern declarations matching `eac3_data.c`, including pointer table `ff_eac3_mantissa_vq[8]`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared interface for E-AC-3 decoder/encoder modules.
- **Risks:** Header/table shape mismatch would be catastrophic at compile/runtime; currently aligned.
- **Study notes:** Keep declaration dimensions in sync with table definitions.

## `sources/multimedia/ffmpeg/libavcodec/eac3dec.c`
- **Purpose:** Implements core E-AC-3 decode-side logic shown here: spectral extension application, AHT coeff decode, header parsing.
- **Important symbols/config:** `ff_eac3_apply_spectral_extension`, `idct6`, `ff_eac3_decode_transform_coeffs_aht_ch`, `ff_eac3_parse_header`, `EAC3GaqMode`.
- **Dependencies:** AC-3 decode infrastructure (`ac3dec.h`, parser/header types, bit allocation tables), `eac3_data.h`, RNG dithering via `av_lfg_get`.
- **Integration role:** Consumes parsed bitstream syntax into decode state (`AC3DecodeContext`) and prepares transform coeffs for synthesis.
- **Risks:** Complex bit parsing branches; malformed streams can stress bounds. Unsupported features are explicitly noted (enhanced coupling, reduced sample rate, transient pre-noise handling partial/ignored).
- **Study notes:** Track per-block/channel state transitions (`exp_strategy`, coupling, AHT eligibility) carefully; many later decode steps assume consistent state.

## `sources/multimedia/ffmpeg/libavcodec/eac3enc.c`
- **Purpose:** E-AC-3 encoder glue and header writer, plus frame exponent strategy LUT initialization.
- **Important symbols/config:** `eac3_frame_expstr_index_tab`, `eac3_exponent_init`, `ff_eac3_get_frame_exp_strategy`, `ff_eac3_set_cpl_states`, `eac3_output_frame_header`, `ff_eac3_encoder`.
- **Dependencies:** AC-3 encoder core (`ac3enc.h`, `ff_ac3_float_encode_init`, options), `eac3_data.h` frame strategy table, bit writer (`put_bits`).
- **Integration role:** Extends AC-3 encoder core for E-AC-3 framing/syntax and codec registration.
- **Risks:** Header bitfield correctness is critical for decoder interoperability; many optional syntax paths are hardcoded off.
- **Study notes:** Compare emitted flags with decoder expectations (`num_blocks==6`, frame-exp strategy mode, converter strategy fields).

## `sources/multimedia/ffmpeg/libavcodec/eac3enc.h`
- **Purpose:** Declares E-AC-3-specific helper APIs used by AC-3 encode pipeline.
- **Important symbols/config:** `ff_eac3_get_frame_exp_strategy`, `ff_eac3_set_cpl_states`.
- **Dependencies:** `ac3enc.h` (`AC3EncodeContext`).
- **Integration role:** Interface boundary between generic AC-3 encode flow and E-AC-3 extensions.
- **Risks:** Low; API misuse can desync strategy/coupling signaling.
- **Study notes:** Call order matters before header emission.

## `sources/multimedia/ffmpeg/libavcodec/eacmv.c`
- **Purpose:** Decoder for EA CMV paletted video with intra/inter 4x4 block coding and two-frame references.
- **Important symbols/config:** `CmvContext`, `cmv_decode_intra`, `cmv_decode_inter`, `cmv_motcomp`, `cmv_process_header`, `ff_eacmv_decoder`.
- **Dependencies:** core decode APIs, palette handling, image size validation.
- **Integration role:** Standalone codec module registered as `AV_CODEC_ID_CMV`.
- **Risks:** Boundary-sensitive block motion copy; truncation checks exist but rely on multiple pointer arithmetic branches.
- **Study notes:** Inter path mixes last and second-last reference usage (`0xFF` marker semantics).

## `sources/multimedia/ffmpeg/libavcodec/eaidct.c`
- **Purpose:** EA-specific integer 8x8 IDCT used by several EA codecs (TGQ/TQI/MAD).
- **Important symbols/config:** transform constants (`ASQRT`, `A4`, `A2`, `A5`), macro pipeline `IDCT_TRANSFORM`, `ff_ea_idct_put_c`.
- **Dependencies:** `eaidct.h`, clipping utility (`av_clip_uint8`).
- **Integration role:** Shared pixel-domain reconstruction primitive.
- **Risks:** Macro-heavy math is hard to audit; precision/rounding assumptions are codec-coupled.
- **Study notes:** Fast path in `ea_idct_col` when AC terms are zero is important for performance.

## `sources/multimedia/ffmpeg/libavcodec/eaidct.h`
- **Purpose:** Declaration for EA IDCT output function.
- **Important symbols/config:** `ff_ea_idct_put_c`.
- **Dependencies:** standard integer/ptrdiff headers.
- **Integration role:** Shared include for EA decoders.
- **Risks:** None beyond ABI/signature consistency.
- **Study notes:** Single entry point simplifies SIMD replacement opportunities.

## `sources/multimedia/ffmpeg/libavcodec/eamad.c`
- **Purpose:** Decoder for EA MAD (Madcow) YUV420P video using custom macroblock syntax + MPEG-like intra VLC.
- **Important symbols/config:** `MadContext`, `decode_block_intra`, `decode_motion`, `decode_mb`, `calc_quant_matrix`, `ff_eamad_decoder`.
- **Dependencies:** block DSP, byte swap DSP, MPEG1 RL VLC tables, `eaidct`.
- **Integration role:** Standalone EA codec decode path with reference-frame inter prediction.
- **Risks:** Motion-comp offset arithmetic and bitstream integrity are high-risk; malformed streams can trigger early invalid-data exits.
- **Study notes:** MADe frame type does not update reference frame, which affects subsequent prediction behavior.

## `sources/multimedia/ffmpeg/libavcodec/eatgq.c`
- **Purpose:** Decoder for EA TGQ YUV420P video with mixed block modes (full coeff, DC-only, motion copy).
- **Important symbols/config:** `TgqContext`, `tgq_decode_block`, `tgq_decode_mb`, `tgq_calculate_qtable`, `ff_eatgq_decoder`.
- **Dependencies:** bytestream parser, bitreader LE mode, `eaidct`, AAN scales.
- **Integration role:** EA TGQ codec module with persistent last-frame reference for motion mode.
- **Risks:** Mode-dependent parsing complexity; invalid motion vectors and truncated bit payloads are explicit failure points.
- **Study notes:** `mode > 12` implies compressed DCT payload length-prefixed per macroblock.

## `sources/multimedia/ffmpeg/libavcodec/eatgv.c`
- **Purpose:** Decoder for EA TGV paletted video with custom unpacking for keyframes and vector/codebook interframes.
- **Important symbols/config:** `TgvContext`, `unpack`, `tgv_decode_inter`, dynamic `mv_codebook` / `block_codebook`, `ff_eatgv_decoder`.
- **Dependencies:** bitreader LE, realloc helpers, palette handling.
- **Integration role:** Handles both intra chunk `kVGT` and inter chunks in one decoder state machine.
- **Risks:** Dynamic allocation sizes come from bitstream; guarded but still complex. Vector indices and motion bounds must stay validated.
- **Study notes:** Inter vectors may reference previous frame blocks or inline raw/packed 4x4 blocks.

## `sources/multimedia/ffmpeg/libavcodec/eatqi.c`
- **Purpose:** Decoder for EA TQI YUV420P video, MPEG1 intra block decode with EA IDCT.
- **Important symbols/config:** `TqiContext`, `tqi_decode_mb`, `tqi_calculate_qtable`, `tqi_idct_put`, `ff_eatqi_decoder`.
- **Dependencies:** MPEG12 intra block decode (`ff_mpeg1_decode_block_intra`), block/bswap DSP, `eaidct`.
- **Integration role:** Simpler all-intra EA codec path (no inter reference frame state here).
- **Risks:** Relies on swapped bitstream buffer and correct dimensions; decode error path still marks `got_frame=1` after `goto end`.
- **Study notes:** Quant matrix derived from `quant` byte via `(215 - 2*quant)*5` scaling.

## `sources/multimedia/ffmpeg/libavcodec/elbg.c`
- **Purpose:** Implements ELBG (Enhanced Linde-Buzo-Gray) vector quantizer/codebook generation.
- **Important symbols/config:** `ELBGContext`, `avpriv_elbg_do`, `avpriv_elbg_free`, `do_elbg`, `do_shiftings`, `simple_lbg`, `init_elbg`.
- **Dependencies:** libavutil alloc/random/assert helpers.
- **Integration role:** Utility algorithm used by codecs/tools needing codebook optimization.
- **Risks:** Integer overflow managed with saturating patterns but still intricate; recursion in `init_elbg` depends on buffer sizing assumptions.
- **Study notes:** Performance hotspot is nearest-codebook assignment loop; includes utility-driven cell shifting heuristic beyond plain LBG.

## `sources/multimedia/ffmpeg/libavcodec/elbg.h`
- **Purpose:** Public API for ELBG context lifecycle and execution.
- **Important symbols/config:** opaque `ELBGContext`, `avpriv_elbg_do`, `avpriv_elbg_free`.
- **Dependencies:** `AVLFG` random state type.
- **Integration role:** Thin interface for callers to reuse persistent ELBG state across runs.
- **Risks:** Caller must provide allocated `codebook`/`closest_cb`; `flags` must be zero.
- **Study notes:** `num_steps` is a quality/speed tradeoff knob.

## `sources/multimedia/ffmpeg/libavcodec/elsdec.c`
- **Purpose:** Entropy Logarithmic-Scale arithmetic decoder implementation for bit and unsigned Exp-Golomb-like symbols.
- **Important symbols/config:** `Ladder[174]`, `els_exp_tab`, `ff_els_decoder_init`, `ff_els_decode_bit`, `ff_els_decode_unsigned`.
- **Dependencies:** `elsdec.h`, libavutil memory/error/read helpers.
- **Integration role:** Reusable entropy primitive for codecs/containers using ELS coding.
- **Risks:** Stateful arithmetic decoder is sensitive to boundary conditions; EOF/error propagation via `ctx->err` is central.
- **Study notes:** `ff_els_decode_unsigned` lazily grows rung tree (`rem_rung_list`) and must handle realloc pointer relocation safely.

## `sources/multimedia/ffmpeg/libavcodec/elsdec.h`
- **Purpose:** Types and API for ELS decoder state/rung trees.
- **Important symbols/config:** `ElsDecCtx`, `ElsRungNode`, `ElsUnsignedRung`, `ELS_EXPGOLOMB_LEN`.
- **Dependencies:** std integer/types headers.
- **Integration role:** Contract header for modules using ELS bit decoding.
- **Risks:** Caller must uninit rung lists (`ff_els_decoder_uninit`) to avoid leaks.
- **Study notes:** `ElsUnsignedRung` persists adaptive probability state across decoded symbols.

## `sources/multimedia/ffmpeg/libavcodec/encode.c`
- **Purpose:** Generic libavcodec encoding pipeline internals (buffer allocation, send/receive API plumbing, validation, metadata propagation).
- **Important symbols/config:** `EncodeContext`, `ff_get_encode_buffer`, `ff_encode_encode_cb`, `avcodec_send_frame`, `avcodec_receive_packet`, `ff_encode_preinit`, `encode_preinit_video/audio`.
- **Dependencies:** broad libavutil + codec internals, optional LCMS2 for ICC profile generation, frame-thread encoder support.
- **Integration role:** Shared core used by all encoders; enforces common behavior and invariants.
- **Risks:** Central, high-impact file; regressions affect many codecs. Complex state machine around draining/EAGAIN and packet/frame buffering.
- **Study notes:** Key correctness points are refcounted packet guarantees, timestamp/duration defaults, and strict format/channel-layout preinit checks.

## `sources/multimedia/ffmpeg/libavcodec/encode.h`
- **Purpose:** Public internal declarations/macros for generic encode helpers.
- **Important symbols/config:** `FF_INPUT_BUFFER_MIN_SIZE`, `ff_encode_get_frame`, `ff_get_encode_buffer`, `ff_alloc_packet`, `ff_samples_to_time_base`, `ff_check_codec_matrices`.
- **Dependencies:** `avcodec.h`, `packet.h`, `libavutil/frame.h`.
- **Integration role:** API surface consumed by codec-specific encoders and encode core.
- **Risks:** Misuse of helper contracts (blank packet/frame assumptions) can break memory/refcount guarantees.
- **Study notes:** Matrix range checker and sample/time-base conversion inlines are common reusable utilities.

