# Research: sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_deblock_neon.S

Source group: `group-023418-c0750a7bea2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/arm/Makefile`
- **Purpose:** Build map for ARM-specific `libavcodec` objects, split by codec subsystem and CPU feature tier.
- **Important symbols/config:** `OBJS-$(CONFIG_*)`, `ARMV5TE-OBJS-*`, `ARMV6-OBJS-*`, `VFP-OBJS-*`, `NEON-OBJS-*`, `ARCH_HEADERS = mathops.h`.
- **Dependencies:** FFmpeg configure-time feature macros (`CONFIG_*`) and CPU capability gating in corresponding init code.
- **Integration role:** Central dispatch of which ARM source units are compiled into the final codec library.
- **Risks / study notes:** Functionality/perf can silently change if `CONFIG_*` or arch flags differ; many init files assume these objects were built.

### `sources/multimedia/ffmpeg/libavcodec/arm/aac.h`
- **Purpose:** Inline NEON helpers for AAC spectral multiply/sign operations.
- **Important symbols/config:** `VMUL2`, `VMUL4`, `VMUL2S`, `VMUL4S`; guarded by `#if HAVE_NEON_INLINE`.
- **Dependencies:** `config.h`, ARM inline asm support, caller-provided packed `idx/sign` bitfields and scale tables.
- **Integration role:** Hot-path primitive layer used by AAC ARM code to avoid function-call overhead.
- **Risks / study notes:** Highly ABI/compiler-sensitive inline asm constraints; bitfield packing assumptions are critical.

### `sources/multimedia/ffmpeg/libavcodec/arm/aacpsdsp_init_arm.c`
- **Purpose:** Runtime wiring of AAC Parametric Stereo DSP function pointers for ARM.
- **Important symbols/config:** `ff_psdsp_init_arm`, `have_neon()`, assignments into `PSDSPContext`.
- **Dependencies:** `libavutil/arm/cpu.h`, `libavcodec/aacpsdsp.h`, NEON symbol definitions in asm.
- **Integration role:** Enables NEON PS kernels only when CPU supports them.
- **Risks / study notes:** Some declared NEON helpers are not assigned here (intentional split across call sites or dead declarations).

### `sources/multimedia/ffmpeg/libavcodec/arm/aacpsdsp_neon.S`
- **Purpose:** NEON implementations for AAC PS kernels (square accumulation, pair multiply, hybrid analysis/synthesis, stereo interpolation).
- **Important symbols/config:** `ff_ps_add_squares_neon`, `ff_ps_mul_pair_single_neon`, `ff_ps_hybrid_*`, `ff_ps_stereo_interpolate_neon`.
- **Dependencies:** `libavutil/arm/asm.S` macros, AAPCS register/stack conventions.
- **Integration role:** Performance-critical backend selected by `ff_psdsp_init_arm`.
- **Risks / study notes:** Complex loop/control flow with alignment-sensitive loads; verify assumptions on `n/len` granularity.

### `sources/multimedia/ffmpeg/libavcodec/arm/ac3dsp_arm.S`
- **Purpose:** Scalar ARM implementation for AC3 BAP histogram updates.
- **Important symbols/config:** `ff_ac3_update_bap_counts_arm`.
- **Dependencies:** Mantissa count table layout (`uint16_t mant_cnt[16]`), BAP stream bytes.
- **Integration role:** Baseline optimized path used regardless of NEON.
- **Risks / study notes:** No bounds checks; correctness depends on valid BAP values in `[0,15]`.

### `sources/multimedia/ffmpeg/libavcodec/arm/ac3dsp_armv6.S`
- **Purpose:** ARMv6 AC3 bit allocation/BAP calculation kernel.
- **Important symbols/config:** `ff_ac3_bit_alloc_calc_bap_armv6`, fallback-to-`memset` path when `snr_offset == -960`.
- **Dependencies:** `ff_ac3_bin_to_band_tab`, `ff_ac3_band_start_tab`, external `bap_tab`.
- **Integration role:** Replaces generic C kernel on ARMv6+ for AC3 bit allocation stage.
- **Risks / study notes:** Tight pointer arithmetic and table indexing; special-case `-960` sentinel is behavior-critical.

### `sources/multimedia/ffmpeg/libavcodec/arm/ac3dsp_init_arm.c`
- **Purpose:** AC3DSP runtime dispatch for ARM/ARMv6/NEON.
- **Important symbols/config:** `ff_ac3dsp_init_arm`, `have_armv6`, `have_neon`; populates `AC3DSPContext`.
- **Dependencies:** CPU flags from `av_get_cpu_flags()`, symbol presence from asm objects.
- **Integration role:** Chooses best available kernels per function category.
- **Risks / study notes:** Mixed granularity dispatch (baseline + ARMv6 + NEON) means partial acceleration states are expected.

### `sources/multimedia/ffmpeg/libavcodec/arm/ac3dsp_neon.S`
- **Purpose:** NEON AC3 primitives (exponent min, float->fixed24, exponent extraction, butterfly sum-of-squares).
- **Important symbols/config:** `ff_ac3_exponent_min_neon`, `ff_float_to_fixed24_neon`, `ff_ac3_extract_exponents_neon`, `ff_ac3_sum_square_butterfly_*`.
- **Dependencies:** Input length assumptions (often multiples matching vector width).
- **Integration role:** Assigned by `ff_ac3dsp_init_arm` for heavy decode math.
- **Risks / study notes:** Minimal tail handling; callers must satisfy block-size contracts.

### `sources/multimedia/ffmpeg/libavcodec/arm/asm-offsets.h`
- **Purpose:** Hardcoded struct offsets for ARM asm access to `MpegEncContext`.
- **Important symbols/config:** `Y_DC_SCALE`, `C_DC_SCALE`, `BLOCK_LAST_INDEX`, etc.
- **Dependencies:** Exact `MpegEncContext` memory layout at generation time.
- **Integration role:** Bridges C struct fields to hand-written asm without C-offsetof at runtime.
- **Risks / study notes:** Fragile if struct layout changes; normally regenerated/validated by build system conventions.

### `sources/multimedia/ffmpeg/libavcodec/arm/audiodsp_arm.h`
- **Purpose:** ARM audio DSP init declaration.
- **Important symbols/config:** `ff_audiodsp_init_neon(AudioDSPContext *c)`.
- **Dependencies:** `libavcodec/audiodsp.h`.
- **Integration role:** Header contract between generic ARM init and NEON init unit.
- **Risks / study notes:** Thin wrapper; no logic.

### `sources/multimedia/ffmpeg/libavcodec/arm/audiodsp_init_arm.c`
- **Purpose:** CPU-gated entrypoint for AudioDSP ARM setup.
- **Important symbols/config:** `ff_audiodsp_init_arm`, `have_neon()`.
- **Dependencies:** `av_get_cpu_flags`, `ff_audiodsp_init_neon`.
- **Integration role:** Activates NEON audio ops when present.
- **Risks / study notes:** No fallback assignments here; generic C context must already be initialized.

### `sources/multimedia/ffmpeg/libavcodec/arm/audiodsp_init_neon.c`
- **Purpose:** Install NEON audio vector kernels into `AudioDSPContext`.
- **Important symbols/config:** assigns `vector_clip_int32`, `vector_clipf`, `scalarproduct_int16`.
- **Dependencies:** asm symbols from `audiodsp_neon.S`.
- **Integration role:** Concrete function-pointer replacement layer.
- **Risks / study notes:** Assumes compatible semantics with generic implementations (especially clipping edge behavior).

### `sources/multimedia/ffmpeg/libavcodec/arm/audiodsp_neon.S`
- **Purpose:** NEON implementations for float/int clipping routines.
- **Important symbols/config:** `ff_vector_clipf_neon`, `ff_vector_clip_int32_neon`; `VFP/NOVFP` calling variants.
- **Dependencies:** ABI differences when float args passed in VFP vs core registers.
- **Integration role:** Hot audio post-processing kernels.
- **Risks / study notes:** Length loops assume specific chunk sizes (`8` elements per iteration).

### `sources/multimedia/ffmpeg/libavcodec/arm/blockdsp_arm.h`
- **Purpose:** BlockDSP NEON init declaration.
- **Important symbols/config:** `ff_blockdsp_init_neon(BlockDSPContext *c)`.
- **Dependencies:** `libavcodec/blockdsp.h`.
- **Integration role:** Interface point for ARM block clearing acceleration.
- **Risks / study notes:** None beyond linkage.

### `sources/multimedia/ffmpeg/libavcodec/arm/blockdsp_init_arm.c`
- **Purpose:** Runtime gate for BlockDSP ARM init.
- **Important symbols/config:** `ff_blockdsp_init_arm`, `have_neon`.
- **Dependencies:** CPU flag helpers, NEON init function.
- **Integration role:** Enables NEON block clear operations.
- **Risks / study notes:** Relies on upstream generic initialization for non-NEON.

### `sources/multimedia/ffmpeg/libavcodec/arm/blockdsp_init_neon.c`
- **Purpose:** Assign NEON block clear functions.
- **Important symbols/config:** `clear_block`, `clear_blocks`.
- **Dependencies:** asm symbols `ff_clear_block_neon`, `ff_clear_blocks_neon`.
- **Integration role:** Small but high-frequency primitive acceleration.
- **Risks / study notes:** Semantics straightforward (zeroing fixed-size arrays).

### `sources/multimedia/ffmpeg/libavcodec/arm/blockdsp_neon.S`
- **Purpose:** NEON zero-fill kernels for one or six 8x8 coefficient blocks.
- **Important symbols/config:** `.rept 8` and `.rept 8*6` stores in `ff_clear_block(s)_neon`.
- **Dependencies:** Correct block memory layout (16-bit elements).
- **Integration role:** Used in decode loops to reset transform blocks quickly.
- **Risks / study notes:** No bounds checks; caller must provide correct buffer size.

### `sources/multimedia/ffmpeg/libavcodec/arm/cabac.h`
- **Purpose:** ARMv6T2 inline CABAC bit-decoder for H.264 entropy decoding.
- **Important symbols/config:** `get_cabac_inline_arm`, `H264_*_OFFSET` table offsets, `UNCHECKED_BITSTREAM_READER`.
- **Dependencies:** `CABACContext`, `ff_h264_cabac_tables`, compiler inline asm support.
- **Integration role:** Replaces generic bit decoding in an extreme hot path.
- **Risks / study notes:** Very sensitive to undefined behavior/ABI; hard to audit, but central for decode correctness.

### `sources/multimedia/ffmpeg/libavcodec/arm/dca.h`
- **Purpose:** ARMv6 inline `decode_blockcodes` for DCA/DTS coefficient unpacking.
- **Important symbols/config:** `decode_blockcodes`, use of `smmul/smlabb`, `ff_inverse[levels]`.
- **Dependencies:** ARMv6 inline asm, non-Thumb, GCC version constraints.
- **Integration role:** Fast integer math path in DCA decode.
- **Risks / study notes:** Assumes valid `levels` range and precomputed reciprocal table.

### `sources/multimedia/ffmpeg/libavcodec/arm/flacdsp_arm.S`
- **Purpose:** ARM implementations of FLAC LPC reconstruction (`order`-dependent fast paths).
- **Important symbols/config:** `ff_flac_lpc_16_arm`, helpers `flac_lpc_16_1_arm`, `_2_arm`.
- **Dependencies:** `add_sh` macro behavior, coefficient/sample buffers, stack-passed `len`.
- **Integration role:** Core sample reconstruction acceleration for FLAC decode.
- **Risks / study notes:** Multiple loop variants; off-by-one handling at odd tails is subtle.

### `sources/multimedia/ffmpeg/libavcodec/arm/flacdsp_init_arm.c`
- **Purpose:** FLACDSP ARM init.
- **Important symbols/config:** sets `c->lpc16 = ff_flac_lpc_16_arm` unconditionally.
- **Dependencies:** asm symbol availability.
- **Integration role:** Always-on ARM specialization for LPC16 regardless of CPU subfeatures.
- **Risks / study notes:** No CPU feature guard; assumes baseline ARM instruction compatibility.

### `sources/multimedia/ffmpeg/libavcodec/arm/fmtconvert_init_arm.c`
- **Purpose:** Runtime selection for int32->float conversion/multiply kernels.
- **Important symbols/config:** VFP assignment first, NEON overrides if available.
- **Dependencies:** `have_vfp_vm`, `have_neon`, `FmtConvertContext`.
- **Integration role:** Chooses best scalar-vector backend for AC3/DCA-style conversion routines.
- **Risks / study notes:** Implicit precedence NEON > VFP; caller assumptions on `len` multiples remain external.

### `sources/multimedia/ffmpeg/libavcodec/arm/fmtconvert_neon.S`
- **Purpose:** NEON int32-to-float conversion with scalar or per-8-array multipliers.
- **Important symbols/config:** `ff_int32_to_float_fmul_scalar_neon`, `_array8_neon`; `VFP/NOVFP` parameter variants.
- **Dependencies:** `config.h`, NEON conversion ops (`vcvt`), aligned/vectorizable lengths.
- **Integration role:** High-throughput conversion path for audio decode postprocessing.
- **Risks / study notes:** Loop structure strongly assumes `len` is multiple of 8.

### `sources/multimedia/ffmpeg/libavcodec/arm/fmtconvert_vfp.S`
- **Purpose:** VFP fallback/alternative for int32->float conversions.
- **Important symbols/config:** `ff_int32_to_float_fmul_array8_vfp`, `_scalar_vfp`; FPSCR RunFast mode manipulation.
- **Dependencies:** VFP register mode semantics, ARM EABI argument mapping.
- **Integration role:** Used when VFP present without NEON, or where selected by init ordering.
- **Risks / study notes:** Temporarily rewrites FPSCR; correctness depends on restoring prior state on all exits.

### `sources/multimedia/ffmpeg/libavcodec/arm/g722dsp_init_arm.c`
- **Purpose:** ARM init for G.722 DSP.
- **Important symbols/config:** assigns `dsp->apply_qmf = ff_g722_apply_qmf_neon` on NEON.
- **Dependencies:** CPU flags, external NEON asm kernel.
- **Integration role:** Enables faster QMF stage in G.722 codec path.
- **Risks / study notes:** Single-function acceleration; minimal dispatch complexity.

### `sources/multimedia/ffmpeg/libavcodec/arm/g722dsp_neon.S`
- **Purpose:** NEON QMF filter for G.722 (`prev_samples` dot-product with fixed coefficients).
- **Important symbols/config:** `ff_g722_apply_qmf_neon`, embedded `qmf_coeffs` table.
- **Dependencies:** Input layout of 24 `int16_t` history samples; coefficient symmetry.
- **Integration role:** Replaces scalar FIR in codec inner loop.
- **Risks / study notes:** Constants are hardcoded in asm; any spec/table updates require manual sync.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264chroma_init_arm.c`
- **Purpose:** ARM init for H.264 chroma MC put/avg kernels.
- **Important symbols/config:** sets `put_h264_chroma_pixels_tab[]` and `avg_*` for widths 8/4/2 when `bit_depth==8` and NEON.
- **Dependencies:** `H264ChromaContext`, NEON asm symbols.
- **Integration role:** Motion compensation dispatch layer for chroma planes.
- **Risks / study notes:** Explicitly excludes high bit depth; fallback path must handle >8-bit.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264cmc_neon.S`
- **Purpose:** NEON H.264/RV40/VC1 chroma MC kernels with macro-generated variants.
- **Important symbols/config:** macros `h264_chroma_mc8/4/2`, `put`/`avg`, codec-specific bias handling (`rv40bias`, VC1 offset).
- **Dependencies:** `config_components.h` feature flags, pixel interpolation math constants.
- **Integration role:** Implements actual chroma interpolation primitives selected by multiple codec modules.
- **Risks / study notes:** Large macro matrix increases maintenance risk; ensure each generated symbol matches init assignments.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264dsp_init_arm.c`
- **Purpose:** H.264 DSP ARM dispatch (loop filters, weighting, IDCT, startcode finder).
- **Important symbols/config:** `h264dsp_init_neon`, `ff_h264dsp_init_arm`, `have_setend` -> `ff_startcode_find_candidate_armv6`.
- **Dependencies:** CPU flags and bit-depth/chroma-format gating.
- **Integration role:** Central per-context acceleration selector for H.264 decode.
- **Risks / study notes:** Conditional `idct_add8` only for `chroma_format_idc<=1`; behavior differs across profiles.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264dsp_neon.S`
- **Purpose:** NEON H.264 loop filter + weighted/biweighted prediction kernels.
- **Important symbols/config:** macros for luma/chroma filtering, `ff_weight_h264_pixels_{16,8,4}_neon`, `ff_biweight_*`.
- **Dependencies:** `neon.S` helper macros, strict assumptions on block widths/heights and strides.
- **Integration role:** Core deblocking and prediction math backend in H.264 reconstruction.
- **Risks / study notes:** Heavy macro/control complexity; sign/rounding branches in weighting are easy regression points.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264idct_neon.S`
- **Purpose:** NEON H.264 IDCT + DC-only add + batched block add wrappers (4x4 and 8x8 forms).
- **Important symbols/config:** `ff_h264_idct_add*`, `ff_h264_idct8_*`, local `scan8` lookup.
- **Dependencies:** `nnzc` maps from caller, block layout conventions, stride/pixel type assumptions.
- **Integration role:** Applies transform coefficients into destination pixels during decode.
- **Risks / study notes:** Runtime choice between full IDCT and DC-only by coefficient checks is performance-critical and fragile if nnzc semantics change.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264pred_init_arm.c`
- **Purpose:** ARM NEON wiring for H.264 intra prediction modes (8x8/16x16).
- **Important symbols/config:** `h264_pred_init_neon`; codec-specific exclusions (RV40/VP7/VP8/SVQ3).
- **Dependencies:** `H264PredContext`, codec ID enum, bit depth/chroma format.
- **Integration role:** Populates prediction function tables with NEON variants where semantically valid per codec.
- **Risks / study notes:** Mixed codec reuse means selective disabling is correctness-critical.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264pred_neon.S`
- **Purpose:** NEON implementations of 8x8/16x16 intra prediction modes (DC/vertical/horizontal/plane and special DC variants).
- **Important symbols/config:** `ff_pred16x16_*_neon`, `ff_pred8x8_*_neon`, helper macros `ldcol.8`, `add16x8`.
- **Dependencies:** Neighbor availability/packing as expected by caller.
- **Integration role:** Intra reconstruction primitives assigned by H264 predictor init.
- **Risks / study notes:** DC variants with asymmetric neighbor sets (`l0t/0lt/l00/0l0`) require careful mode mapping.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264qpel_init_arm.c`
- **Purpose:** Massive table initialization for H.264 qpel put/avg kernels (16 and 8 width, 16 subpel positions).
- **Important symbols/config:** `put_h264_qpel_pixels_tab[2][16]`, `avg_*`; NEON-only, `bit_depth==8`.
- **Dependencies:** Complete symbol set from `h264qpel_neon.S`.
- **Integration role:** Binds fractional-pel motion compensation entrypoints.
- **Risks / study notes:** High risk of mismatch if one symbol missing/renamed; table completeness is essential.

### `sources/multimedia/ffmpeg/libavcodec/arm/h264qpel_neon.S`
- **Purpose:** NEON qpel interpolation engine with macro-generated put/avg functions for all `mcXY` modes and block sizes.
- **Important symbols/config:** lowpass macros (`lowpass_8`, `_v/_h/_hv`, `_l2`), generated `ff_{put,avg}_h264_qpel{8,16}_mc..`.
- **Dependencies:** `neon.S` transpose/swap helpers, scratch stack buffers, strict stride/alignment contracts.
- **Integration role:** Implements the full qpel MC backend used by H.264 decoder motion compensation.
- **Risks / study notes:** Extremely complex control flow and temporary stack allocation; tail safety depends entirely on fixed block geometry.

### `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_arm.h`
- **Purpose:** Declaration for NEON HEVC DSP init.
- **Important symbols/config:** `ff_hevc_dsp_init_neon(HEVCDSPContext*, bit_depth)`.
- **Dependencies:** `libavcodec/hevc/dsp.h`.
- **Integration role:** Interface boundary for ARM HEVC init path.
- **Risks / study notes:** No logic; used by `hevcdsp_init_arm.c`.

### `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_deblock_neon.S`
- **Purpose:** NEON HEVC deblocking filters for luma/chroma, horizontal/vertical.
- **Important symbols/config:** `ff_hevc_{v,h}_loop_filter_{luma,chroma}_neon`, macros `hevc_loop_filter_*`.
- **Dependencies:** tc/beta argument layout (loaded from pointer arrays), `neon.S` transpose helpers.
- **Integration role:** In-loop filter acceleration in HEVC reconstruction.
- **Risks / study notes:** Branch-heavy mask logic and partial-write paths (`bypasswrite`) are sensitive to threshold interpretation.

### `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_idct_neon.S`
- **Purpose:** Large NEON HEVC transform/residual suite: add-residual (4/8/16/32), IDCT/DC-IDCT for 8/10-bit, luma transform helpers.
- **Important symbols/config:** `ff_hevc_add_residual_*`, `ff_hevc_idct_*_{8,10}_neon`, macro-generated `tr_16x4/tr_32x4` passes, transform table `trans`.
- **Dependencies:** heavy macro framework, temporary stack buffers, exact coefficient matrix constants.
- **Integration role:** Core HEVC inverse transform and residual merge backend.
- **Risks / study notes:** Highest complexity in this group; two-pass staged transforms and stack alignment code are major audit points.

### `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_init_arm.c`
- **Purpose:** ARM entrypoint for HEVC DSP initialization.
- **Important symbols/config:** `ff_hevc_dsp_init_arm`, NEON gate and call to `ff_hevc_dsp_init_neon`.
- **Dependencies:** CPU detection and NEON implementation unit.
- **Integration role:** Enables all HEVC ARM SIMD acceleration from one hook.
- **Risks / study notes:** Bit-depth-specific behavior delegated downstream; this layer is simple dispatcher only.

