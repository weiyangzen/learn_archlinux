# Research: sources/multimedia/ffmpeg/libavcodec/aom_film_grain_template.c

Source group: `group-023306-93ba9bc9283e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/amrwbdec.c`
- **Purpose:** Full AMR-WB speech decoder (bitstream parse -> ACELP/CELP synthesis -> 16 kHz output, including synthetic high-band reconstruction).
- **Important symbols/config:**
  - `AMRWBContext` stores long-lived decoder state (ISF/ISP history, excitation history, gains, filter memories, PRNG).
  - `amrwb_decode_init()` sets mono default layout/rate, initializes ACELP/CELP helper contexts.
  - `amrwb_decode_frame()` is the main pipeline with per-subframe decode/synthesis/postfiltering.
  - Mode-specific paths: `decode_isf_indices_36b/46b`, `decode_pitch_lag_low/high`, `decode_fixed_vector`, `hb_synthesis`.
- **Dependencies:** `amrwbdata.h` tables, `amr.h` bitstream layout, ACELP/CELP helper modules (`acelp_*`, `celp_*`), FFmpeg frame/buffer APIs.
- **Integration role:** Registered as `ff_amrwb_decoder`; outputs `AV_SAMPLE_FMT_FLTP`, supports mono/stereo.
- **Risks / caveats:**
  - Multiple `XXX` comments indicate spec/reference mismatches and precision doubts.
  - Bad frame handling is basic (silence), SID mode unimplemented (`PATCHWELCOME`).
  - Heavy statefulness; subtle regressions likely if changing history/memmove logic.
- **Study notes:** Trace one subframe end-to-end (`decode_pitch_vector` -> gains -> excitation postprocessing -> `synthesis` -> upsample + HB path) to understand control/data flow.

---

### `sources/multimedia/ffmpeg/libavcodec/anm.c`
- **Purpose:** Decoder for Deluxe Paint Animation frames (PAL8 + opcode-based pixel ops).
- **Important symbols/config:**
  - `AnmContext` keeps reusable frame and palette.
  - `decode_init()` reads initial palette from extradata.
  - `op()` performs copy/fill/skip runs with wrapping across lines.
  - `decode_frame()` interprets ANM opcodes and updates frame buffer.
- **Dependencies:** `bytestream2` helpers, FFmpeg frame reuse (`ff_reget_buffer`), palette plane semantics.
- **Integration role:** `ff_anm_decoder` video decoder emitting `AV_PIX_FMT_PAL8`.
- **Risks / caveats:**
  - Unknown opcodes/padding paths return `PATCHWELCOME` or invalid data.
  - Decode can terminate early on destination exhaustion; malformed streams can truncate visual output.
- **Study notes:** Focus on opcode branch (`count/type` encoding) and how `OP()` maps to copy/fill/skip semantics.

---

### `sources/multimedia/ffmpeg/libavcodec/ansi.c`
- **Purpose:** Renders ANSI/ASCII terminal streams into PAL8 bitmap frames.
- **Important symbols/config:**
  - `AnsiContext` stores cursor state, font, attributes, parser state machine.
  - State machine: `STATE_NORMAL`, `STATE_ESCAPE`, `STATE_CODE`, `STATE_MUSIC_PREAMBLE`.
  - `execute_code()` handles CSI commands (cursor, erase, mode switch, SGR colors/styles).
  - `set_palette()` builds CGA + extended 256-color palette.
- **Dependencies:** VGA/CGA font tables, draw helper `ff_draw_pc_font`, FFmpeg frame buffer APIs.
- **Integration role:** `ff_ansi_decoder`; dynamic dimension changes based on mode control sequences.
- **Risks / caveats:**
  - Partial ANSI support; unsupported escapes logged/request-sampled.
  - Argument handling caps at `MAX_NB_ARGS`; overflow is warned but extra args ignored.
  - Mode changes reallocate frame and can alter dimensions mid-stream.
- **Study notes:** Read `execute_code()` first; it defines most terminal behavior and rendering semantics.

---

### `sources/multimedia/ffmpeg/libavcodec/aom_film_grain.c`
- **Purpose:** AOM/AV1 film grain synthesis entrypoints + AFGS1 metadata parsing/attachment.
- **Important symbols/config:**
  - `ff_aom_apply_film_grain()` dispatches by pixel format/bit depth and copies untouched planes.
  - `ff_aom_parse_film_grain_sets()` parses ITU-T T.35 payload into up to 8 cached grain param sets.
  - `ff_aom_attach_film_grain_sets()` adds parsed sets as frame side data.
  - `gaussian_sequence[2048]` provides deterministic noise source.
- **Dependencies:** `aom_film_grain_template.c` specialized functions, `get_bits`, `AVFilmGrainParams` APIs, AVBuffer/side-data management.
- **Integration role:** Shared utility used by AV1-related decode paths needing post-decode grain application.
- **Risks / caveats:**
  - Parser is dense and bit-precise; small bitstream parsing changes can break compatibility.
  - Strict validation returns `AVERROR_INVALIDDATA`; malformed payloads fully clear set state.
- **Study notes:** Map parse fields to `AVFilmGrainAOMParams` fields while reading; this clarifies later synthesis behavior.

---

### `sources/multimedia/ffmpeg/libavcodec/aom_film_grain.h`
- **Purpose:** Public/internal interface for AOM film grain parse/apply lifecycle.
- **Important symbols/config:**
  - `AVFilmGrainAFGS1Params` with `enable` and `sets[8]`.
  - APIs: apply grain, parse set payload, attach sets to frame, uninit/free.
- **Dependencies:** `libavutil/film_grain_params.h`, AVBuffer types.
- **Integration role:** Contract layer between parsers/decoders and grain synthesis implementation.
- **Risks / caveats:** Ownership semantics rely on buffer refs; misuse can leak or double-unref.
- **Study notes:** Keep this header paired with `aom_film_grain.c` to track lifetime expectations.

---

### `sources/multimedia/ffmpeg/libavcodec/aom_film_grain_template.c`
- **Purpose:** Bit-depth-templated core AV1 grain generation and per-block application logic.
- **Important symbols/config:**
  - Macro specialization for 8-bit and >8-bit (`entry`, `SCALING_SIZE`, `HBD_DECL/CALL`).
  - Core stages:
    - `generate_grain_y_c`, `generate_grain_uv_c` (AR-filtered grain LUTs).
    - `generate_scaling` (piecewise-linear scaling LUT from control points).
    - `fgy_32x32xn_c` / `fguv_32x32xn_c` (apply grain with overlap blending).
    - `apply_film_grain` loops block rows.
- **Dependencies:** shared helpers from `aom_film_grain.c` (`get_random_number`, `round2`, constants), `bit_depth_template.c`.
- **Integration role:** Performance-critical pixel-domain implementation behind public apply function.
- **Risks / caveats:**
  - Macro-heavy template code is hard to refactor safely.
  - Boundary/overlap code paths are intricate (especially chroma subsampling corners).
- **Study notes:** Validate understanding by following one 32x32 block in overlap and non-overlap cases.

---

### `sources/multimedia/ffmpeg/libavcodec/apac.c`
- **Purpose:** Decoder for Marian’s A-pac audio using adaptive delta coding + bitstream buffering.
- **Important symbols/config:**
  - `ChContext`: per-channel adaptive parameters (`bit_length`, `block_length`, `last_delta`, FIFO).
  - `APACContext`: bit reservoir (`bitstream`, `index`, `size`) and parse state (`skip`, `cur_ch`).
  - `get_code()` updates coding mode; `apac_decode()` handles packet accumulation + sample reconstruction.
- **Dependencies:** `get_bits`, `AVAudioFifo`, FFmpeg buffer API.
- **Integration role:** Supports streaming/partial packet decoding by carrying unconsumed bits across calls.
- **Risks / caveats:**
  - Malformed bit lengths trigger hard reset/error.
  - `frame->nb_samples` provisional sizing can be large before final FIFO min-selection.
  - Stateful cross-packet logic (`skip`, `cur_ch`, `have_code`) is easy to break.
- **Study notes:** Understand the two-phase model: parse compressed blocks into per-channel FIFO, then drain equal sample count to output frame.

---

### `sources/multimedia/ffmpeg/libavcodec/apedec.c`
- **Purpose:** Full Monkey’s Audio lossless decoder across many codec versions/compression levels.
- **Important symbols/config:**
  - `APEContext` central state: version/compression config, entropy coder state, predictor state, adaptive filters, buffers.
  - Version-dispatched function pointers for entropy and predictor decode paths.
  - Range coder + Rice/unary decoding families (`ape_decode_value_*`, `range_*`).
  - Multi-stage reconstruction: entropy decode -> adaptive filters -> predictor -> decorrelation -> PCM format output.
- **Dependencies:** CRC tables, byte/bitstream helpers, `lossless_audiodsp`, `bswapdsp`, FFmpeg audio frame APIs.
- **Integration role:** Major legacy codec decoder with compatibility across historical APE bitstream revisions.
- **Risks / caveats:**
  - Very high algorithmic complexity and version branching; regressions likely from small edits.
  - Pointer/history-buffer sliding logic is delicate.
  - Old-version quirks (offset handling, overread allowances) require careful maintenance.
- **Study notes:** Start with init dispatch (`ape_decode_init`) and `ape_decode_frame` top-level loop, then deep-dive one entropy+predictor path (e.g., >=3990).

---

### `sources/multimedia/ffmpeg/libavcodec/apng.h`
- **Purpose:** Shared APNG constants for dispose/blend operations and frame control chunk sizing.
- **Important symbols/config:**
  - Dispose ops: `NONE`, `BACKGROUND`, `PREVIOUS`.
  - Blend ops: `SOURCE`, `OVER`.
  - `APNG_FCTL_CHUNK_SIZE` = payload size of `fcTL`.
- **Dependencies:** None beyond consumers in APNG decoder/encoder code.
- **Integration role:** Prevents magic numbers and keeps APNG semantic constants centralized.
- **Risks / caveats:** Low risk; correctness depends on spec-aligned constants.
- **Study notes:** Use as reference when reading APNG chunk parsing/render composition code.

---

### `sources/multimedia/ffmpeg/libavcodec/aptx.c`
- **Purpose:** Shared aptX/aptX HD core: quantization tables, dither generation, inverse quantization, predictor updates.
- **Important symbols/config:**
  - Large static table sets for standard and HD modes (`ff_aptx_quant_tables`).
  - `ff_aptx_generate_dither()` derives subband dither from codeword history.
  - `ff_aptx_invert_quantize_and_prediction()` reconstructs per-subband states.
  - `ff_aptx_init()` validates stereo and initializes mode/block size.
- **Dependencies:** `aptx.h` structures/helpers, `mathops`.
- **Integration role:** Shared engine used by both encoder and decoder implementations.
- **Risks / caveats:**
  - Table integrity is critical; accidental edits silently degrade codec fidelity.
  - Fixed-point arithmetic/rounding and clip behavior are sensitive.
- **Study notes:** Compare `aptx_process_subband` flow with spec-style ADPCM predictor adaptation.

---

### `sources/multimedia/ffmpeg/libavcodec/aptx.h`
- **Purpose:** Common aptX type system, constants, inline DSP helpers, parity/sync utilities.
- **Important symbols/config:**
  - Core structs: `Channel`, `Prediction`, `Quantize`, `InvertQuantize`, `AptXContext`.
  - QMF constants and FIR coefficients (`aptx_qmf_outer_coeffs`, `aptx_qmf_inner_coeffs`).
  - Inline primitives: circular push, convolution, rounded shifts (`RSHIFT_SIZE`), parity checks.
- **Dependencies:** `mathops`, FFmpeg integer read/write utils, `avcodec.h`.
- **Integration role:** Shared contract/header for `aptx.c`, `aptxdec.c`, `aptxenc.c`.
- **Risks / caveats:** Shift/rounding macros assume valid shift ranges; wrong caller inputs can cause undefined behavior.
- **Study notes:** Understanding `Prediction` and parity helpers here makes encoder/decoder code much easier to follow.

---

### `sources/multimedia/ffmpeg/libavcodec/aptxdec.c`
- **Purpose:** aptX/aptX HD decoder frontend: unpack codewords, run shared reconstruction, synthesize PCM.
- **Important symbols/config:**
  - QMF synthesis tree (`aptx_qmf_polyphase_synthesis`, `aptx_qmf_tree_synthesis`).
  - Codeword unpackers: `aptx_unpack_codeword`, `aptxhd_unpack_codeword`.
  - `aptx_decode_samples()` performs per-block decode + parity sync check.
  - `aptx_decode_frame()` packet loop, outputs planar S32.
- **Dependencies:** `aptx.h`/`aptx.c` shared logic and FFmpeg decode buffer APIs.
- **Integration role:** Registers both `ff_aptx_decoder` and `ff_aptx_hd_decoder`.
- **Risks / caveats:**
  - Sync/parity failure currently hard-errors frame decode.
  - Assumes packet size is multiple of codec block size; trailing bytes ignored by returned consumed size logic.
- **Study notes:** Decode path mirrors encoder path in reverse; useful to study both together.

---

### `sources/multimedia/ffmpeg/libavcodec/aptxenc.c`
- **Purpose:** aptX/aptX HD encoder frontend: QMF analysis, quantization, parity insertion, packetization.
- **Important symbols/config:**
  - `AptXEncContext` adds `AudioFrameQueue` for PTS/duration tracking.
  - QMF analysis tree (`aptx_qmf_tree_analysis`) splits 4 PCM samples -> 4 subbands.
  - `aptx_quantize_difference()` chooses codewords via interval search + dithered error model.
  - `aptx_insert_sync()` enforces sync parity by minimal-error parity flip.
- **Dependencies:** shared aptX core (`aptx.c/h`), `audio_frame_queue`, FFmpeg encode APIs.
- **Integration role:** Registers aptX and aptX HD encoders; outputs codec block-aligned packets.
- **Risks / caveats:**
  - Quality sensitive to fixed-point quantization details and parity correction heuristic.
  - Requires input frame sizes in multiples of 4 samples (pads via codec internals).
- **Study notes:** Verify symmetry with decoder: packed fields, parity bit rules, and QMF direction.

---

### `sources/multimedia/ffmpeg/libavcodec/apv.h`
- **Purpose:** APV codec constants/enums from spec sections (bitstream signature, PBU types, formats, limits, profiles, metadata IDs).
- **Important symbols/config:**
  - `APV_SIGNATURE` (`'aPv1'`), PBU type IDs, transform/block sizes.
  - Chroma/profile enums and coefficient bounds.
  - Tile count/size constraints and metadata type IDs.
- **Dependencies:** None beyond APV parser/codec modules that include it.
- **Integration role:** Central canonical constants for APV implementation consistency.
- **Risks / caveats:** Low direct risk; wrong constants would cause spec-incompatible parsing/validation.
- **Study notes:** Treat as a spec map; useful for validating parser checks against standard limits.

