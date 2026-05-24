# Research: sources/gaming/wine/libs/gsm/src/gsm_destroy.c

Source group: `group-020057-b1d3a4fd59ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/gsm/src/add.c`
- **Purpose:** Core fixed-point arithmetic helpers for GSM math (saturating add/sub, multiply variants, normalization, shifts, division).
- **Important symbols/config:** `saturate`, `gsm_add/sub/mult/mult_r`, `gsm_L_add/sub`, `gsm_norm`, `gsm_asr/asl`, `gsm_div`, `bitoff[256]`; depends on `MIN_WORD`, `MAX_WORD`, `SASR`.
- **Dependencies:** `private.h` type/macros (`word`, `longword`, limits, shifts), `assert`.
- **Integration role:** Low-level primitive layer used throughout LPC/LTP/RPE/filters for bit-exact fixed-point behavior.
- **Risks:** Shift behavior is compiler-sensitive (guarded partly by `#ifdef SASR`); `assert`-guarded preconditions vanish in release; exact semantics rely on 16/32-bit type expectations.
- **Study notes:** `gsm_norm` is a fast leading-bit normalization via lookup table; `gsm_div` implements spec’s positive constrained division loop.

### `sources/gaming/wine/libs/gsm/src/code.c`
- **Purpose:** Top-level encoder pipeline for one 160-sample frame.
- **Important symbols/config:** `Gsm_Coder`, state buffers `S->dp0`, `S->e`; 4 subframes of 40 samples.
- **Dependencies:** `Gsm_Preprocess`, `Gsm_LPC_Analysis`, `Gsm_Short_Term_Analysis_Filter`, `Gsm_Long_Term_Predictor`, `Gsm_RPE_Encoding`, `GSM_ADD`.
- **Integration role:** Orchestrates full analysis path and updates residual history (`dp0`) for future frames.
- **Risks:** Pointer arithmetic assumes exact buffer layout/guard samples; correctness depends on state persistence and call order.
- **Study notes:** The residual update step that was once separate is inlined for speed.

### `sources/gaming/wine/libs/gsm/src/decode.c`
- **Purpose:** Top-level decoder DSP path from decoded parameters to 160 PCM samples.
- **Important symbols/config:** `Gsm_Decoder`, internal `Postprocessing` deemphasis + truncation/upscaling (`& 0xFFF8`).
- **Dependencies:** `Gsm_RPE_Decoding`, `Gsm_Long_Term_Synthesis_Filtering`, `Gsm_Short_Term_Synthesis_Filter`, arithmetic macros.
- **Integration role:** Inverse of encoder DSP chain after bit unpacking.
- **Risks:** Bit-exact output depends on postprocessing constants/state `msr`; state misuse across streams will corrupt output.
- **Study notes:** `drp = S->dp0 + 120` mirrors encoder’s residual-history convention.

### `sources/gaming/wine/libs/gsm/src/gsm_create.c`
- **Purpose:** Allocate and initialize `gsm_state`.
- **Important symbols/config:** `gsm_create`, `nrp` initialized to `40`.
- **Dependencies:** `malloc`, `memset`, struct layout from headers.
- **Integration role:** Required constructor for encoder/decoder stateful API.
- **Risks:** No custom allocator hooks; failure returns `NULL`.
- **Study notes:** Zero-init is critical since many filters are recursive/stateful.

### `sources/gaming/wine/libs/gsm/src/gsm_decode.c`
- **Purpose:** Bitstream unpacking front-end + call into `Gsm_Decoder`.
- **Important symbols/config:** `gsm_decode`; standard GSM frame parsing with `GSM_MAGIC`; optional `WAV49` packed half-frame mode using `frame_index`/`frame_chain`.
- **Dependencies:** `private.h` types/macros, `Gsm_Decoder`.
- **Integration role:** Public decode API boundary from bytes to PCM.
- **Risks:** Very fragile manual bit extraction; assumes caller provides full frame bytes; malformed/short buffers can read OOB.
- **Study notes:** `WAV49` path is stateful across alternating calls; standard path validates magic nibble and returns `-1` on mismatch.

### `sources/gaming/wine/libs/gsm/src/gsm_destroy.c`
- **Purpose:** Release `gsm_state`.
- **Important symbols/config:** `gsm_destroy`.
- **Dependencies:** `free`.
- **Integration role:** API lifecycle counterpart to `gsm_create`.
- **Risks:** None beyond normal lifetime correctness.
- **Study notes:** Accepts `NULL` safely.

### `sources/gaming/wine/libs/gsm/src/gsm_encode.c`
- **Purpose:** Public encode API: run coder then pack parameters into GSM bytes.
- **Important symbols/config:** `gsm_encode`; normal GSM packing and optional `WAV49` dual-frame packing with chain/index state.
- **Dependencies:** `Gsm_Coder`, state flags (`wav_fmt`, `frame_index`, `frame_chain`).
- **Integration role:** API boundary from 160 PCM samples to compressed frame bytes.
- **Risks:** Dense bit packing is error-prone; no destination-size checks; wav49 path depends on correct call sequencing.
- **Study notes:** Comment block documents exact bit widths for all encoded parameters.

### `sources/gaming/wine/libs/gsm/src/gsm_option.c`
- **Purpose:** Runtime option getter/setter.
- **Important symbols/config:** `gsm_option`, options: `GSM_OPT_LTP_CUT`, `VERBOSE`, `FAST`, `FRAME_CHAIN`, `FRAME_INDEX`, `WAV49`; compile-time guards determine availability.
- **Dependencies:** compile flags (`LTP_CUT`, `NDEBUG`, `FAST`, `USE_FLOAT_MUL`, `WAV49`).
- **Integration role:** Lets callers toggle codec behavior and retrieve current settings.
- **Risks:** Returns `-1` for unsupported options silently if build excludes feature; semantics depend on build config.
- **Study notes:** Return value is previous/current option value, while `val` (if non-null) sets new value.

### `sources/gaming/wine/libs/gsm/src/gsm_print.c`
- **Purpose:** Debug utility to parse and print GSM frame parameters.
- **Important symbols/config:** `gsm_print`, `GSM_MAGIC` check, formatted dumps of `LARc`, `Nc/bc/Mc/xmaxc`, and `xmc`.
- **Dependencies:** `stdio`, same unpack logic as normal GSM (non-WAV49) decode.
- **Integration role:** Diagnostics/inspection tool, not core DSP.
- **Risks:** Duplicated unpack logic can drift from encoder/decoder if edited inconsistently.
- **Study notes:** `gsm s` argument is unused in this implementation.

### `sources/gaming/wine/libs/gsm/src/long_term.c`
- **Purpose:** Long-term prediction analysis/synthesis (LTP) for each 40-sample subframe.
- **Important symbols/config:** `Gsm_Long_Term_Predictor`, `Gsm_Long_Term_Synthesis_Filtering`; multiple algorithm variants via `USE_FLOAT_MUL`, `FAST`, `LTP_CUT`, plus runtime `S->fast`/`S->ltp_cut`.
- **Dependencies:** Arithmetic helpers, `gsm_DLB` and `gsm_QLB` tables, state `nrp`.
- **Integration role:** Core pitch-lag/gain estimation in encoder and LTP reconstruction in decoder.
- **Risks:** Many `#ifdef` variants increase maintenance and behavioral divergence risk; float fast paths may not be bit-exact with integer paths.
- **Study notes:** Encoder quantizes LTP gain into `bc` (0..3); decoder maps `bcr` via `gsm_QLB` and clamps invalid `Ncr` using previous `nrp`.

### `sources/gaming/wine/libs/gsm/src/lpc.c`
- **Purpose:** LPC analysis chain for each frame (autocorrelation → reflection coeffs → LAR transform → quantization).
- **Important symbols/config:** `Gsm_LPC_Analysis`, internal `Autocorrelation`, `Reflection_coefficients`, `Transformation_to_Log_Area_Ratios`, `Quantization_and_coding`; optional fast float autocorrelation.
- **Dependencies:** Fixed-point ops (`gsm_norm`, `gsm_div`, multipliers), constants inline-equivalent to tables.
- **Integration role:** Produces `LARc[8]` used by short-term analysis/synthesis filters.
- **Risks:** Temporarily rescales input `s` in-place; stability relies on fixed-point saturation and recursion edge handling.
- **Study notes:** Schur recursion early-outs with zeros when unstable (`|P[1]| > P[0]`), preventing invalid reflection coefficients.

### `sources/gaming/wine/libs/gsm/src/preprocess.c`
- **Purpose:** Input preprocessing for encoder: downscale, DC-offset compensation (high-pass), and preemphasis.
- **Important symbols/config:** `Gsm_Preprocess`; state vars `z1`, `L_z2`, `mp`; constants `32735` and `-28180`.
- **Dependencies:** Arithmetic macros (`SASR`, `GSM_MULT_R`, `GSM_L_ADD`, `GSM_ADD`), persistent `gsm_state`.
- **Integration role:** First encoder stage before LPC/LTP/RPE.
- **Risks:** Recursive filter state must remain stream-consistent; any state reset/cross-stream reuse causes audible artifacts.
- **Study notes:** Expects 160-sample frame and updates state every sample.

### `sources/gaming/wine/libs/gsm/src/rpe.c`
- **Purpose:** RPE encoding/decoding stages (weighting, grid selection, APCM quantization, inverse quantization, grid positioning).
- **Important symbols/config:** `Gsm_RPE_Encoding`, `Gsm_RPE_Decoding`; helpers `Weighting_filter`, `RPE_grid_selection`, `APCM_*`, `RPE_grid_positioning`.
- **Dependencies:** Fixed-point helpers and tables `gsm_NRFAC`, `gsm_FAC` (weighting taps mostly inlined).
- **Integration role:** Converts long-term residual into compact per-subframe RPE parameters (`Mc`, `xmaxc`, `xMc`), and reconstructs excitation on decode.
- **Risks:** Assumes caller-provided guard samples around `e` (`-5..44`); fallthrough `switch` in grid positioning is intentional and easy to break during refactor.
- **Study notes:** Encoder does quantize + immediate inverse-quantize to produce reconstructed residual for feedback loop.

### `sources/gaming/wine/libs/gsm/src/short_term.c`
- **Purpose:** Short-term analysis and synthesis filtering using decoded/interpolated LAR coefficients.
- **Important symbols/config:** `Gsm_Short_Term_Analysis_Filter`, `Gsm_Short_Term_Synthesis_Filter`; interpolation blocks for sample ranges 0–12, 13–26, 27–39, 40–159; optional fast float filter paths.
- **Dependencies:** LAR decode constants (inline), arithmetic helpers, state arrays `u`, `v`, `LARpp`, and toggle `j`.
- **Integration role:** Connects LPC coefficients to sample-domain residual/signal transforms on both encode and decode.
- **Risks:** Stateful recursive filters are not share-safe across concurrent streams on one `gsm_state`; duplicated integer/float implementations can diverge subtly.
- **Study notes:** Analysis and synthesis share the same interpolation/`LARp_to_rp` logic, differing only in filter recurrence equations/state arrays.

### `sources/gaming/wine/libs/gsm/src/table.c`
- **Purpose:** Central definition of codec constant tables (LAR quantization, LTP decision/levels, weighting, APCM factors).
- **Important symbols/config:** `gsm_A/B/MIC/MAC`, `gsm_INVA`, `gsm_DLB`, `gsm_QLB`, `gsm_H`, `gsm_NRFAC`, `gsm_FAC`; `#define GSM_TABLE_C` controls definition site.
- **Dependencies:** Header declarations in `private.h`/`gsm.h`.
- **Integration role:** Shared constant source for modules that don’t inline constants.
- **Risks:** Some modules inline equivalent constants; divergence risk if one side changes.
- **Study notes:** File notes this explicitly: many tables are intentionally inlined at use sites for speed/legacy reasons.

