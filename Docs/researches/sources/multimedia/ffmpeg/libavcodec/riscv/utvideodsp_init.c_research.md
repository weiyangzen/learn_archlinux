# Research: sources/multimedia/ffmpeg/libavcodec/riscv/utvideodsp_init.c

Source group: `group-023461-3959f0bc0f1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/rv40dsp_rvv.S`
- **Purpose:** RVV implementation of RV40 chroma motion compensation (`put` and `avg`) for 8-wide and 4-wide blocks.
- **Important symbols/config:** `rv40_bias` lookup table; core macro `do_chroma_mc type unroll`; exported funcs `ff_put_rv40_chroma_mc{8,4}_rvv` and `ff_avg_rv40_chroma_mc{8,4}_rvv`.
- **Dependencies:** `libavutil/riscv/asm.S`; requires RVV (`zve32x`) and some entry points require `zba`.
- **Integration role:** Backend hot-path for RV40 decoder chroma interpolation, selected by higher-level DSP init code.
- **Risks/study notes:** Complex multi-branch control flow for `(x,y)` fractional cases; repeated `vsetvli` reconfiguration and `vxrm` writes are correctness-sensitive; unroll path (`a3 >= 3`) changes loop stride and must stay aligned with height semantics.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/sbrdsp_init.c`
- **Purpose:** Runtime binding of SBR DSP function pointers to RVV implementations.
- **Important symbols/config:** `ff_sbrdsp_init_riscv`; checks `HAVE_RVV`, `AV_CPU_FLAG_RVV_F32`, `AV_CPU_FLAG_RVB`, and `ff_get_rv_vlenb()`.
- **Dependencies:** `libavcodec/sbrdsp.h`, CPU-flag APIs.
- **Integration role:** Dispatch layer between AAC/SBR decoder logic and ISA-specific kernels.
- **Risks/study notes:** `autocorrelate` is enabled with RVV F32 even without RVB, while several others need RVB; `hf_apply_noise[]` only assigned when `vlenb <= 32`, so larger VLEN paths rely on generic fallback.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/sbrdsp_rvv.S`
- **Purpose:** RVV float kernels for SBR primitives: sums, autocorrelation, HF generation/filtering, and noise application.
- **Important symbols/config:** `ff_sbr_sum64x5_rvv`, `ff_sbr_sum_square_rvv`, `ff_sbr_autocorrelate_rvv`, `ff_sbr_hf_gen_rvv`, `ff_sbr_hf_g_filt_rvv`, `ff_sbr_hf_apply_noise_{0..3}_rvv`; macro `hf_apply_noise`.
- **Dependencies:** RVV float/vector ops (`zve32f`), `zba`/`b` extensions in some funcs, external `ff_sbr_noise_table`.
- **Integration role:** Compute-intensive inner loops of SBR reconstruction.
- **Risks/study notes:** `hf_apply_noise` manipulates sign/parity and wraps index with `0x1ff`; correctness depends on table periodicity and parity handling. Some funcs use `NOHWF` ABI shims, so calling-convention assumptions should be rechecked on toolchain changes.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/startcode_rvb.S`
- **Purpose:** Scalar bitmanip startcode candidate scanner (find first zero byte offset).
- **Important symbols/config:** `ff_startcode_find_candidate_rvb`; macro `lx` abstracts `lw/ld/lq`; uses `orc.b` + `ctz`.
- **Dependencies:** RISC-V bitmanip (`zbb`), XLEN-dependent load size.
- **Integration role:** Fast prefilter for VC-1/bitstream parsing before full startcode checks.
- **Risks/study notes:** Tail semantics intentionally differ from strict `strnlen` unless commented `minu` is enabled; careful with unaligned head handling and buffer-end comparisons.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/startcode_rvv.S`
- **Purpose:** RVV startcode candidate scanner via vector compare to zero.
- **Important symbols/config:** `ff_startcode_find_candidate_rvv` loops `vsetvli`/`vfirst.m`.
- **Dependencies:** RVV integer (`zve32x`).
- **Integration role:** Preferred startcode candidate finder on RVV-capable CPUs.
- **Risks/study notes:** Assumes `a1` length semantics and returns processed-byte count; vector chunking behavior varies with VLEN but algorithm is VLEN-agnostic.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/svqenc_init.c`
- **Purpose:** Bind SVQ1 encoder SSD primitive to RVV implementation.
- **Important symbols/config:** `ff_svq1enc_init_riscv`; sets `c->ssd_int8_vs_int16`.
- **Dependencies:** `AV_CPU_FLAG_RVV_I32` + `AV_CPU_FLAG_RVB`.
- **Integration role:** Encoder-side cost computation acceleration.
- **Risks/study notes:** Conservative gating (requires RVB) may leave performance on table if kernel itself does not strictly need all gated features.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/svqenc_rvv.S`
- **Purpose:** Vectorized SSD between signed 8-bit and signed 16-bit arrays.
- **Important symbols/config:** `ff_ssd_int8_vs_int16_rvv`; uses widen-subtract then MAC accumulation/reduction.
- **Dependencies:** RVV integer (`zve32x`) plus `zba`.
- **Integration role:** Hot primitive for motion/search scoring in SVQ1 encoder.
- **Risks/study notes:** Mixed element-width `vsetvli` transitions are subtle; relies on signed widening behavior (`vwsub.wv`) and total accumulation fitting expected return type.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/takdsp_init.c`
- **Purpose:** Install RVV TAK decorrelation kernels.
- **Important symbols/config:** `ff_takdsp_init_riscv` assigns `decorrelate_ls/sr/sm/sf`.
- **Dependencies:** `AV_CPU_FLAG_RVV_I32` and `AV_CPU_FLAG_RVB`.
- **Integration role:** Audio decode post-processing acceleration for TAK.
- **Risks/study notes:** All four pointers are swapped atomically under one flag check, simplifying dispatch consistency.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/takdsp_rvv.S`
- **Purpose:** RVV integer decorrelation implementations for TAK.
- **Important symbols/config:** `ff_decorrelate_ls_rvv`, `sr`, `sm`, `sf`; `sf` sets `vxrm`.
- **Dependencies:** RVV integer (`zve32x`), `zba`.
- **Integration role:** Sample-domain channel decorrelation transforms.
- **Risks/study notes:** `ff_decorrelate_sf_rvv` uses shift/multiply/rounded shift chain; rounding mode and arithmetic right shifts are algorithm-critical.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/utvideodsp_init.c`
- **Purpose:** Hook RVV UTVideo RGB plane restore functions.
- **Important symbols/config:** `ff_utvideodsp_init_riscv` assigns `restore_rgb_planes`; `restore_rgb_planes10` only with RVB.
- **Dependencies:** `AV_CPU_FLAG_RVV_I32`; optional `AV_CPU_FLAG_RVB`.
- **Integration role:** Post-decode plane reconstruction.
- **Risks/study notes:** 10-bit path guarded more strictly; mixed fallback possible (8-bit optimized, 10-bit generic).

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/utvideodsp_rvv.S`
- **Purpose:** RVV restore kernels for UTVideo 8-bit and 10-bit RGB planes.
- **Important symbols/config:** `ff_restore_rgb_planes_rvv`, `ff_restore_rgb_planes10_rvv`; constants `-0x80`, `-0x200`, mask `0x3FF`.
- **Dependencies:** RVV integer (`zve32x`) and `zba`.
- **Integration role:** Applies green-plane delta restoration into R/B, per line and width.
- **Risks/study notes:** Line-stride normalization (`linesize - width`) done up front; 10-bit path explicitly masks to 10 bits (wrap semantics, not saturation).

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vc1dsp_init.c`
- **Purpose:** Central VC-1 RISC-V DSP dispatcher.
- **Important symbols/config:** `ff_vc1dsp_init_riscv`; assigns put/avg mspel, inverse transforms, startcode finder, unescape.
- **Dependencies:** layered checks on `HAVE_RV`, `HAVE_RVV`, `AV_CPU_FLAG_RVI/RVB_BASIC/RVV_I32/RVV_I64`, and `ff_rv_vlen_least(128)`.
- **Integration role:** Wires scalar, RVB, and RVV implementations by feature granularity.
- **Risks/study notes:** `startcode_find_candidate` can be overwritten from RVB to RVV when available; transform DC variants depend on `RVV_I64`, so partial optimization combinations are expected.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vc1dsp_rvi.S`
- **Purpose:** XLEN64 scalar copy kernels for VC-1 mspel “put pixels” base case.
- **Important symbols/config:** `ff_put_pixels8x8_rvi`, `ff_put_pixels16x16_rvi`.
- **Dependencies:** built only for `__riscv_xlen >= 64`.
- **Integration role:** Non-vector fallback/fast path for exact-copy mspel position.
- **Risks/study notes:** Ignores `rnd` parameter (as expected for pure copy); assumes contiguous row width of 8/16 bytes.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vc1dsp_rvv.S`
- **Purpose:** RVV VC-1 inverse transforms, mspel averaging, and bitstream unescape.
- **Important symbols/config:** `inv_trans_dc` macro emits 8x8/8x4/4x8/4x4 DC kernels; shared transform helpers `ff_vc1_inv_trans_{8,4}_rvv`; `ff_avg_pixels{16x16,8x8}_rvv`; `ff_vc1_unescape_buffer_rvv`.
- **Dependencies:** `zve32x`, `zve64x` for some DC paths, `zba`.
- **Integration role:** Core decode math and residual application for VC-1 on RVV.
- **Risks/study notes:** `ff_vc1_unescape_buffer_rvv` is stateful across vector chunks (tracks prior bytes via slides); boundary/last-byte logic is delicate and high-risk for off-by-one regressions.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/videodsp.S`
- **Purpose:** Optional prefetch primitive using Zicbop.
- **Important symbols/config:** `ff_prefetch_rv_zicbop`.
- **Dependencies:** `HAVE_RV_ZICBOP`.
- **Integration role:** Generic video DSP helper for cache prefetch by stride/height.
- **Risks/study notes:** Emits `prefetch.r`; on unsupported hardware behavior depends on build/runtime assumptions.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/videodsp_init.c`
- **Purpose:** Assign prefetch callback in `VideoDSPContext`.
- **Important symbols/config:** `ff_videodsp_init_riscv`; unconditional assignment under compile-time `HAVE_RV_ZICBOP`.
- **Dependencies:** No runtime CPU check available for Zicbop (explicit TODO).
- **Integration role:** Enables generic prefetch hook for users of `VideoDSPContext`.
- **Risks/study notes:** Potential NOP/illegal-instruction risk is acknowledged in comments; correctness depends on toolchain/target ABI guarantees for Zicbop-enabled builds.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vorbisdsp_init.c`
- **Purpose:** Bind Vorbis inverse coupling kernel for RVV.
- **Important symbols/config:** `ff_vorbisdsp_init_riscv` assigns `vorbis_inverse_coupling`.
- **Dependencies:** `AV_CPU_FLAG_RVV_I32` and `AV_CPU_FLAG_RVB`.
- **Integration role:** Decoder-side stereo channel reconstruction acceleration.
- **Risks/study notes:** Single-pointer replacement, low dispatch complexity.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vorbisdsp_rvv.S`
- **Purpose:** RVV float inverse coupling transform (`mag`/`ang`).
- **Important symbols/config:** `ff_vorbis_inverse_coupling_rvv`; uses sign injection and min/max split around zero.
- **Dependencies:** `zve32f`, `zba`.
- **Integration role:** Hot loop for Vorbis residue reconstruction.
- **Risks/study notes:** Correctness relies on signed-zero behavior in `vfsgnj`/`vfmin`/`vfmax`; tests should include edge cases around ±0 and denormals.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp7dsp_init.c`
- **Purpose:** Initialize VP7/VP8-transform related VP7 DSP callbacks.
- **Important symbols/config:** `ff_vp7dsp_init_riscv`; local wrapper `ff_vp7_idct_dc_add_rvv` computes scalar DC then calls shared add kernel.
- **Dependencies:** RVV I32 + RVB + VLEN>=128; some funcs additionally XLEN64 / RVV_I64.
- **Integration role:** Connects VP7 decoder transform/add paths.
- **Risks/study notes:** Feature matrix is split; some callbacks remain generic on narrower capabilities.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp7dsp_rvv.S`
- **Purpose:** RVV VP7 transforms and DC add kernels.
- **Important symbols/config:** `ff_vp7_luma_dc_wht_rvv`, `ff_vp7_idct_add_rvv`, `ff_vp7_idct_dc_add4{y,uv}_rvv`; reuses shared `ff_vp78_idct_dc_add4*`.
- **Dependencies:** mix of `zve32x`/`zve64x`, some under XLEN64 guard.
- **Integration role:** Block transform reconstruction for VP7 decode.
- **Risks/study notes:** Uses stack scratch and clears coefficient blocks in-place; must match caller expectations on block zeroing.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp8dsp.h`
- **Purpose:** RISC-V VP8 DSP declaration macros.
- **Important symbols/config:** macro families `VP8_LF_*`, `VP8_MC`, `VP8_EPEL`, `VP8_BILIN`.
- **Dependencies:** includes generic `libavcodec/vp8dsp.h`.
- **Integration role:** Reduces prototype duplication across init/asm files.
- **Risks/study notes:** Pure declaration layer; naming consistency is critical because init files rely on macro-generated symbol names.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp8dsp_init.c`
- **Purpose:** Runtime binding of VP8/VP7 motion-comp and IDCT functions.
- **Important symbols/config:** `ff_vp78dsp_init_riscv` sets MC tables; `ff_vp8dsp_init_riscv` sets IDCT/luma-WHT.
- **Dependencies:** CPU flags (`RV_MISALIGNED`, `RVV_I32`, `RVV_I64`, `RVB`), `ff_rv_vlen_least(128)`, prototypes from `vp8dsp.h`.
- **Integration role:** Populates multi-dimensional function tables (`put_vp8_epel_pixels_tab`, `put_vp8_bilinear_pixels_tab`) for subpel interpolation.
- **Risks/study notes:** Large manual table assignment surface is error-prone; architecture guards (`__riscv_xlen <= 64` for some hv epel funcs) imply intentionally incomplete coverage on wider XLEN.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp8dsp_rvi.S`
- **Purpose:** Scalar copy kernels for VP8 full-pel paths (4/8/16 widths).
- **Important symbols/config:** `ff_put_vp8_pixels{16,8,4}_rvi`.
- **Dependencies:** 16/8 variants need XLEN64; 4-byte variant always available.
- **Integration role:** Base-copy primitives used when no interpolation is needed.
- **Risks/study notes:** Straight row loop; correctness mainly around stride/height iteration.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp8dsp_rvv.S`
- **Purpose:** Major RVV VP8 DSP set: WHT/IDCT, DC add, bilinear and epel motion compensation.
- **Important symbols/config:** static-vl macros `vsetvlstatic8/16`; DC helpers `ff_vp78_idct_dc_add*`; bilinear macros (`bilin_*`); subpel table `subpel_filters`; epel macros emit many `ff_put_vp8_epel*` variants.
- **Dependencies:** `zve32x`, some `zve64x`, plus `zba`; extensive macro codegen.
- **Integration role:** Supplies most VP8 optimized MC/transform kernels selected in init.
- **Risks/study notes:** High macro complexity with many generated symbols; filter coefficient indexing (`a5/a6 - 1`) and combined H/V pipeline buffering are key audit points for correctness and maintenance.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp9_intra_rvv.S`
- **Purpose:** RVV intra prediction kernels for VP9 (DC variants, horizontal, true-motion).
- **Important symbols/config:** macro families `func_dc`, `getdc`, `avgdc`, `tm_sum4`; exported funcs like `ff_dc_*`, `ff_h_*`, `ff_tm_*`.
- **Dependencies:** mostly `zve32x`, some 8x8 DC variants need `zve64x`.
- **Integration role:** Intra predictor implementations bound in VP9 DSP init for 8-bit content.
- **Risks/study notes:** Many functions are macro-generated by size/type; TM mode clamps negatives before narrowing, so signed arithmetic path must remain exact.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp9_mc_rvi.S`
- **Purpose:** Scalar copy motion-comp kernels for VP9 block widths 4/8/16/32/64.
- **Important symbols/config:** `ff_copy{4,8,16,32,64}_rvi`.
- **Dependencies:** 8+ widths under XLEN64; width 4 always.
- **Integration role:** Full-pel no-filter MC fallback/fast path.
- **Risks/study notes:** Assumes misaligned accesses are acceptable when selected (enforced by init flag checks).

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp9_mc_rvv.S`
- **Purpose:** RVV VP9 averaging and bilinear MC kernels for multiple widths.
- **Important symbols/config:** `copy_avg` macro emits `ff_vp9_avg*`; bilinear macro sets emit `ff_{put,avg}_vp9_bilin_*{h,v,hv}_rvv`; helper `vsetvlstatic8`.
- **Dependencies:** `zve32x`; uses `vxrm` for averaging rounding.
- **Integration role:** Provides bilinear interpolation and averaging paths plugged into VP9 MC table.
- **Risks/study notes:** Shared local labels (`.Lbilin_*`) are jump targets across generated funcs, so macro/layout edits can break control flow; coefficient sign handling via `neg`/`vwmaccsu` is subtle.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp9dsp.h`
- **Purpose:** RISC-V VP9 DSP prototype hub.
- **Important symbols/config:** Declares intra predictors and macro-generated prototype sets for 8-tap, bilinear, copy/avg RVV and copy RVI.
- **Dependencies:** VP9 filter enums/macros from generic headers expected by declarations.
- **Integration role:** Contract between asm implementations and init-time table wiring.
- **Risks/study notes:** Broad prototype surface; missing symbol or signature mismatch would fail link or misbind tables.

### FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/vp9dsp_init.c`
- **Purpose:** Populate VP9 DSP context with RISC-V MC and intra-pred implementations.
- **Important symbols/config:** `vp9dsp_mc_init_riscv`, `vp9dsp_intrapred_init_riscv`, public `ff_vp9dsp_init_riscv`; gates on `bpp==8`, CPU flags, VLEN.
- **Dependencies:** `vp9dsp.h` (local prototypes), CPU flag APIs, filter/tx enums from generic VP9 DSP context.
- **Integration role:** Central dispatch for VP9 decode acceleration on RISC-V.
- **Risks/study notes:** Very large manual MC table assignment block is high-maintenance; file header text has visible typo (`Lervvr`) in license comments (non-functional but worth cleanup for source hygiene).

