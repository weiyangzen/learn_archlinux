# Research: sources/multimedia/ffmpeg/libavcodec/arm/synth_filter_init_arm.c

Source group: `group-023420-94053b0c7198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/rv40dsp_init_arm.c`
- **Purpose:** ARM RV40 DSP initializer; wires NEON implementations into `RV34DSPContext`.
- **Important symbols/config:** `DECL_QPEL_*` macros generate qpel prototype declarations; `rv40dsp_init_neon()` populates `put/avg` qpel tables, chroma MC, weighting, and loop-filter callbacks; `ff_rv40dsp_init_arm()` gates on `have_neon(av_get_cpu_flags())`.
- **Dependencies:** `rv34dsp.h` context layout, `libavutil/arm/cpu.h` feature detection, NEON symbols implemented in `.S`.
- **Integration role:** Dispatch layer between generic RV40 DSP and ARM NEON fast paths.
- **Risks:** Table index mapping must exactly match codec motion-vector/qpel position encoding; signature mismatch between C declarations and asm exports would be catastrophic.
- **Study notes:** Verify which qpel indices are intentionally left to generic code (`0`, `2`, `8`) and why.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/rv40dsp_neon.S`
- **Purpose:** NEON kernels for RV40 qpel MC, weighted prediction, and loop filtering.
- **Important symbols/config:** Core macros `qpel_lowpass`, `qpel_lowpass_x2`, `rv40_qpel`; coefficient setup via `vmov.i8 d0/d1` (`52/20` patterns) and shift variants (`s5/s6`); exports `ff_put_*` / `ff_avg_*` for `8x8` and `16x16`, plus `ff_rv40_weight_func_*`, `ff_rv40_*loop_filter*`.
- **Dependencies:** `asm.S`, `neon.S` helpers (`transpose_8x8`, symbol macros), and C-side function-table wiring.
- **Integration role:** Performance-critical RV40 decode inner loops (subpel interpolation + deblocking decisions/application).
- **Risks:** Heavy stack scratch usage and manual alignment logic (`bic ... #7`) are fragile; any coefficient/shift error changes reconstruction output bit-exactness.
- **Study notes:** Trace one representative path (`mc11`/`mc22`) end-to-end to understand two-pass packed intermediate filtering.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/sbcdsp_armv6.S`
- **Purpose:** ARMv6 SIMD-DSP (`smlad/smuad`) implementations of SBC analysis filterbank blocks (`4` and `8` subbands).
- **Important symbols/config:** Exports `ff_sbc_analyze_4_armv6`, `ff_sbc_analyze_8_armv6`; uses packed 16-bit MAC chains and staged `t1/t2` intermediates (including stack spills in 8-subband path).
- **Dependencies:** ARMv6 DSP instruction availability, `consts` table layout expected by SBC core.
- **Integration role:** Non-NEON fast path used when `have_armv6`.
- **Risks:** Offset-heavy load schedule is tightly coupled to coefficient table shape; hard to modify safely without reference vectors.
- **Study notes:** Map load offsets against SBC prototype/cos tables to document table contract explicitly.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/sbcdsp_init_arm.c`
- **Purpose:** ARM SBC DSP initializer plus shared aligned tables used by asm.
- **Important symbols/config:** Exports aligned globals `ff_sbcdsp_joint_bits_mask`, `ff_sbc_input_perm_4`, `ff_sbc_input_perm_8`; endianness-sensitive `PERM` macro; dispatch prefers NEON over ARMv6; NEON input-process funcs gated by `s->increment != 1`.
- **Dependencies:** `sbcdsp.h` context API, ARM CPU feature detection, asm symbols from ARMv6/NEON files.
- **Integration role:** Central ISA dispatch + data table provider for NEON permutation/joint-stereo code.
- **Risks:** Endianness permutation tables are correctness-critical; override order matters (NEON replaces ARMv6).
- **Study notes:** Check how `increment` semantics correspond to packed PCM formats in encoder path.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/sbcdsp_neon.S`
- **Purpose:** NEON SBC hot paths: analysis, scalefactor computation, joint-stereo decisions, and PCM input packing.
- **Important symbols/config:** `SBC_PROTO_FIXED_SCALE=16`; major macros `calc_scalefactors`, `update_joint_stereo_samples`; uses `ff_sbcdsp_joint_bits_mask` and `ff_sbc_input_perm_{4,8}`.
- **Dependencies:** Globals from `sbcdsp_init_arm.c`, SBC sample-buffer layout (`X[2][SBC_X_BUFFER_SIZE]`), NEON support.
- **Integration role:** Main optimized SBC encode DSP path on NEON CPUs.
- **Risks:** Multiple branches for mono/stereo and PCM alignment increase edge-case surface; comments already flag load-alignment inefficiency/TODOs.
- **Study notes:** Validate assumptions about `nsamples` step sizes (`8` or `16`) and behavior at wrap boundaries.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/sbrdsp_init_arm.c`
- **Purpose:** Initializes SBR DSP context with NEON implementations.
- **Important symbols/config:** Assigns sum, QMF shuffle/deinterleave, HF generation/filtering, autocorrelation, and `hf_apply_noise[4]`.
- **Dependencies:** `sbrdsp.h` context contract and NEON symbol set.
- **Integration role:** Dispatch-only layer for AAC SBR accelerated kernels.
- **Risks:** None in logic beyond pointer assignment correctness.
- **Study notes:** Useful map of all SBR kernels expected from ARM backend.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/sbrdsp_neon.S`
- **Purpose:** NEON implementations of SBR math/QMF/noise primitives.
- **Important symbols/config:** Exports `ff_sbr_sum64x5_neon`, `sum_square`, `neg_odd_64`, QMF pre/post/deint variants, `hf_g_filt`, `hf_gen`, `autocorrelate`, and `hf_apply_noise_{0..3}`; noise code references `ff_sbr_noise_table`.
- **Dependencies:** SBR buffer shapes (`[64][2]`, `[40][2]`, etc.), external noise table, VFP/NEON float semantics.
- **Integration role:** High-throughput kernels in SBR decoding/processing stages.
- **Risks:** Complex pointer math and lane/sign manipulation can silently skew spectral reconstruction; relies on exact data layout.
- **Study notes:** Compare each function with scalar reference for operation ordering and rounding sensitivity.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/simple_idct_arm.S`
- **Purpose:** Legacy scalar ARM implementation of `ff_simple_idct_arm` (8x8 integer IDCT).
- **Important symbols/config:** Constants `W1..W7`, `ROW_SHIFT=11`, `COL_SHIFT=20`; row and column passes with fast paths for zero/near-zero rows.
- **Dependencies:** ARM integer ISA only, `asm.S` function macros.
- **Integration role:** Baseline ARM optimized IDCT path for older cores.
- **Risks:** Explicit little-endian packing assumptions in row writeback comments/code; highly branchy, hard to audit.
- **Study notes:** Good reference for algorithmic structure before ISA-specific vectorization.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/simple_idct_armv5te.S`
- **Purpose:** ARMv5TE DSP-enhanced simple IDCT (+ put/add variants with clipping).
- **Important symbols/config:** Helpers `idct_row_armv5te`, `idct_col_armv5te`, `idct_col_put/add`; packed constants `W13/W26/W57`; clip macros `clip`, `aclip`.
- **Dependencies:** ARMv5TE multiply-accumulate halfword instructions; destination pixel buffers for add/put entry points.
- **Integration role:** Faster mid-generation ARM path for IDCT and pixel reconstruction.
- **Risks:** Packed halfword arithmetic/sign handling is subtle; clipping/add paths are dense and easy to regress.
- **Study notes:** Track register alias conventions (`a1..`, `v1..`) to reduce cognitive load when debugging.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/simple_idct_armv6.S`
- **Purpose:** ARMv6 IDCT family (`ff_simple_idct_armv6`, `_add`, `_put`) using DSP instructions and shared macros.
- **Important symbols/config:** Macros `idct_row`, `idct_row4`, `idct_finish*`, `idct_rows`; constants include `W42`, `W42n`, `W46`; uses `usat` in saturated output paths.
- **Dependencies:** ARMv6 DSP ops, stack temp buffer (`128` bytes) for row/column transposition.
- **Integration role:** Main non-NEON IDCT acceleration on ARMv6-class CPUs.
- **Risks:** Macro-heavy control flow can hide signed-shift/rounding bugs; add-path interleaves loads/stores aggressively.
- **Study notes:** Validate output equivalence across plain/add/put variants with coefficient stress cases.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/simple_idct_neon.S`
- **Purpose:** NEON IDCT implementations for in-place transform and put/add-to-pixels.
- **Important symbols/config:** Constant table `idct_coeff_neon` (`W1..W7`, `W4c`); key helpers `idct_row4_neon`, `idct_col4_neon`, store variants `st8/add8/st16`; exports `ff_simple_idct_neon`, `_put_neon`, `_add_neon`.
- **Dependencies:** NEON ISA and data layout of `int16_t` block / 8-bit destinations.
- **Integration role:** Highest-performance ARM path for simple IDCT workloads.
- **Risks:** Pointer rewinds (`-128`, `-120`) and split 4-column processing are non-obvious; any lane-order mistake corrupts block orientation.
- **Study notes:** Diagram memory traversal (first 4 cols, then second 4 cols) to ease maintenance.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/startcode.h`
- **Purpose:** Declares ARMv6 startcode candidate finder API.
- **Important symbols/config:** `int ff_startcode_find_candidate_armv6(const uint8_t *buf, int size);`
- **Dependencies:** Used by VC-1 DSP init/dispatch.
- **Integration role:** Thin interface between C init code and ARM assembly scanner.
- **Risks:** None in header itself.
- **Study notes:** Keep signature synchronized with asm implementation.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/startcode_armv6.S`
- **Purpose:** Fast ARMv6 scan for zero-byte startcode candidates in byte streams.
- **Important symbols/config:** Macros `innerloop4`, `innerloop16`; `PRELOAD_DISTANCE=4`; uses `setend be/le` for word-wise detection logic; multiple fixup labels (`90..99`) resolve exact byte index.
- **Dependencies:** ARMv6 with `setend`, cache prefetch behavior, VC1 caller expecting candidate offset semantics.
- **Integration role:** Assigned to `dsp->startcode_find_candidate` when supported.
- **Risks:** Endianness state switching is delicate; numerous control-flow exits must preserve `setend le` and correct index arithmetic.
- **Study notes:** Pair with scalar reference to verify returned offset convention on boundaries/small buffers.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/synth_filter_init_arm.c`
- **Purpose:** Chooses ARM synth filter implementation for floating-point audio synthesis.
- **Important symbols/config:** Assigns VFP impl if `have_vfp_vm`, then overrides with NEON if available.
- **Dependencies:** `SynthFilterContext` function pointer contract, CPU feature probes.
- **Integration role:** Dispatch layer for MP audio synthesis filter stage.
- **Risks:** Override order intentionally prioritizes NEON; ensure both symbols linked when configs vary.
- **Study notes:** Minimal file; behavior is entirely feature-gated pointer assignment.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/synth_filter_neon.S`
- **Purpose:** NEON implementation of `ff_synth_filter_float_neon`.
- **Important symbols/config:** Handles circular `synth_buf` offset update (`bfc`, `bic`), invokes external `imdct_fn`, then performs windowed accumulation and scaling into `out` plus `synth_buf2`.
- **Dependencies:** ABI-sensitive argument retrieval (`VFP` vs `NOVFP` stack layouts), `av_tx_fn` callback, specific synth buffer/window sizes.
- **Integration role:** High-throughput synthesis stage for NEON-capable decoders.
- **Risks:** Complex pointer wraparound and stack-offset conventions are fragile across calling conventions/config toggles.
- **Study notes:** Confirm register/stack argument mapping in hardfp vs softfp builds before refactoring.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/synth_filter_vfp.S`
- **Purpose:** VFP (non-NEON) optimized `ff_synth_filter_float_vfp`.
- **Important symbols/config:** Extensive `.req` aliases and `inner_loop` macro; saves/restores `FPSCR`, enables RunFast + short-vector mode; calls `imdct_fn`, then computes up/down accumulations and updates `synth_buf2`.
- **Dependencies:** VFP vector mode behavior, `ff_synth_filter` data layout, callback ABI.
- **Integration role:** Fallback accelerated synth filter when VFP exists but NEON may not.
- **Risks:** FPSCR mode manipulation is global-state sensitive; macro-expanded control flow is hard to audit.
- **Study notes:** Verify FPSCR restoration on all exits and keep this in mind during exception/debug scenarios.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/vc1dsp.h`
- **Purpose:** Declares NEON-specific VC-1 DSP init entry.
- **Important symbols/config:** `void ff_vc1dsp_init_neon(VC1DSPContext *dsp);`
- **Dependencies:** `vc1dsp.h` core context definition.
- **Integration role:** Local ARM header bridging generic VC-1 DSP init to NEON initializer.
- **Risks:** None beyond declaration drift.
- **Study notes:** Small but central to keeping ARM init units decoupled.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/vc1dsp_init_arm.c`
- **Purpose:** ARM VC-1 DSP dispatch initializer.
- **Important symbols/config:** If `HAVE_ARMV6 && have_setend(cpu_flags)`, assigns `startcode_find_candidate`; if NEON, calls `ff_vc1dsp_init_neon(dsp)`.
- **Dependencies:** ARM CPU flags, startcode helper symbol, NEON init function.
- **Integration role:** Top-level ARM feature dispatch for VC-1 decode DSP.
- **Risks:** `setend`-dependent path only valid on capable cores; compile-time and runtime gating must stay aligned.
- **Study notes:** Good checkpoint for understanding which VC-1 ops are accelerated at each ISA level.

### FILE: `sources/multimedia/ffmpeg/libavcodec/arm/vc1dsp_init_neon.c`
- **Purpose:** Binds VC-1 NEON kernels into `VC1DSPContext`, plus C wrapper for NEON unescape helper.
- **Important symbols/config:** `DECL_PUT` macro creates 16x16 wrappers from 8x8 mspel kernels; `FN_ASSIGN` populates `put_vc1_mspel_pixels_tab`; `vc1_unescape_buffer_neon()` wraps `ff_vc1_unescape_buffer_helper_neon`.
- **Dependencies:** Many external NEON asm functions (inverse transforms, loop filters, mspel/chroma MC, unescape helper), `AV_RL32` and little-endian/unaligned assumptions (explicitly documented).
- **Integration role:** Central NEON wiring for VC-1 inverse transform, filtering, motion compensation, and bitstream unescaping.
- **Risks:** Unescape wrapper correctness depends on nuanced start/stop and escape-byte handling; table index wiring must exactly match VC-1 interpolation mode encoding.
- **Study notes:** Cross-check wrapper behavior against scalar unescape for edge cases (`size<4`, alignment transitions, trailing bytes).

