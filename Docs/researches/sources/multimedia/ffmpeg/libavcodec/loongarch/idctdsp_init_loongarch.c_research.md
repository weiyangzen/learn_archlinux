# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/idctdsp_init_loongarch.c

Source group: `group-023435-faad75339e65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevcdsp_lsx.c`

- **Purpose**: LoongArch LSX implementation of HEVC motion-compensation primitives that produce 16-bit intermediate buffers (`put_hevc_*`), including:
  - direct copy (`pel pixels`, `src << 6`)
  - qpel 8-tap horizontal/vertical/hv filters
  - epel 4-tap horizontal/vertical/hv filters
- **Important symbols/config**:
  - `ff_hevc_mask_arr`: shuffle masks for 8-wide and 4-wide extraction patterns.
  - Width-specialized kernels: `*_4w/_6w/_8w/.../_64w`.
  - Macro-generated public entry points: `MC_COPY`, `MC`, `MC_HV`.
  - Uses `MAX_PB_SIZE` as destination stride for intermediate `int16_t` buffer layout.
- **Dependencies**:
  - `libavutil/loongarch/loongson_intrinsics.h` (LSX intrinsics/macros like `DUP*` helpers).
  - `hevcdsp_lsx.h` declarations and HEVC filter tables from `libavcodec/hevc/dsp.h` (`ff_hevc_qpel_filters`, `ff_hevc_epel_filters`).
- **Integration role**:
  - Provides function bodies later bound into HEVC DSP context (in init code elsewhere) for LoongArch targets with LSX.
  - Public symbols are `ff_hevc_put_hevc_*_8_lsx` used by decoder MC pipeline.
- **Risks**:
  - Very high complexity and many width/height-tail paths; off-by-one or tail-condition bugs are hard to detect.
  - Relies on preconditions (alignment/valid borders/height multiples in some paths) that are implicit.
  - Macro-heavy style reduces readability and debugger transparency.
- **Study notes**:
  - Read by operation family: `copy` → `hz_8t` → `vt_8t` → `hv_8t` → `hz/vt/hv_4t`.
  - Validate pointer pre-biasing (`src -= 3`, `src -= src_stride_3x`, etc.) against tap size semantics.
  - Track state-carry vectors (`dst10_r`, `src2110`, etc.) to understand sliding-window reuse.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevcdsp_lsx.h`

- **Purpose**: Declaration surface for LoongArch HEVC DSP functions (LSX variants), including put/bi-pred/uni/weighted-uni MC, loop filters, SAO, IDCT, and residual add.
- **Important symbols/config**:
  - Declaration macros: `MC`, `BI_MC`, `UNI_MC`, `UNI_W_MC`, `PEL_UNI_W`.
  - Covers many width combinations and interpolation modes (`pel/qpel/epel`, `h/v/hv`).
- **Dependencies**:
  - `libavcodec/hevc/dsp.h` for HEVC DSP types/constants.
- **Integration role**:
  - Shared ABI contract between implementation files and LoongArch HEVC init logic.
  - Makes symbol naming uniform across many generated variants.
- **Risks**:
  - Header can drift from actual implementations because of large declaration matrix.
  - Missing/extra prototype for one width-mode pair can silently break function-pointer table population at build/link time.
- **Study notes**:
  - Use as capability map: quickly tells which modes/widths are optimized on LoongArch LSX.
  - Compare declared sets with corresponding `.c` files when auditing coverage gaps.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hpeldsp_init_loongarch.c`

- **Purpose**: Runtime dispatcher for Hpel DSP context on LoongArch, enabling LASX implementations when CPU supports LASX.
- **Important symbols/config**:
  - `ff_hpeldsp_init_loongarch(HpelDSPContext *c, int flags)`
  - CPU feature gate: `have_lasx(av_get_cpu_flags())`.
  - Populates `put_pixels_tab` and `put_no_rnd_pixels_tab`.
- **Dependencies**:
  - `libavutil/loongarch/cpu.h`
  - `libavcodec/hpeldsp.h`
  - `hpeldsp_lasx.h`
- **Integration role**:
  - Single point wiring optimized hpel kernels into codec runtime.
- **Risks**:
  - Mixed suffix assignments (`..._lsx` in LASX path) are intentional in places but easy to misread as inconsistency; requires cross-check with symbol availability.
  - `flags` argument currently unused here.
- **Study notes**:
  - Verify each assigned function supports expected width/rounding mode and height constraints.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hpeldsp_lasx.c`

- **Purpose**: LASX/LSX implementations of H.264/MPEG-style half-pel pixel put/interpolation routines (`put_pixels*`, `put_no_rnd_pixels*`).
- **Important symbols/config**:
  - Core helpers: `put_pixels8_l2_8_lsx`, `put_pixels16_l2_8_lsx` (inline asm averaging of two sources).
  - Direct copy: `ff_put_pixels8_8_lasx`, `ff_put_pixels16_8_lsx`.
  - Interpolation variants: `x2`, `y2`, `xy2`, and `no_rnd_*`.
  - Uses both inline LoongArch assembly and C intrinsics (`__lasx_*`, `__lsx_*`).
- **Dependencies**:
  - `loongson_intrinsics.h`, local header `hpeldsp_lasx.h`.
- **Integration role**:
  - Implements function symbols selected by `hpeldsp_init_loongarch.c`.
- **Risks**:
  - Inline asm register/constraint maintenance burden; fragile under refactor.
  - Some routines assume height multiples (documented in comments) and are not fully generic.
  - Mixed LSX/LASX codepaths in one file complicate portability/review.
- **Study notes**:
  - Start from helper kernels (`*_l2_*`) then wrappers (`x2/y2/xy2`) for clearer control-flow.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hpeldsp_lasx.h`

- **Purpose**: Prototype declarations for LoongArch HPel LASX/LSX functions.
- **Important symbols/config**:
  - Exposes all routines used by the init file: put, no-rnd, x/y/xy variants, 8- and 16-wide.
- **Dependencies**:
  - `<stdint.h>`, `<stddef.h>`, `libavutil/attributes.h`.
- **Integration role**:
  - ABI contract for hpeldsp LoongArch backend.
- **Risks**:
  - Name-suffix inconsistency (`..._lsx` declared in LASX header) can confuse maintainers; must match definitions exactly.
- **Study notes**:
  - Treat this as the minimal exported surface; internal static helpers are intentionally absent.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/idctdsp_init_loongarch.c`

- **Purpose**: Runtime initialization of IDCT DSP context for LoongArch LASX.
- **Important symbols/config**:
  - `ff_idctdsp_init_loongarch(...)`
  - Feature gate: `have_lasx(cpu_flags)`.
  - Conditional binding of full IDCT (`idct_put/add/idct`) only when:
    - `lowres` not 1/2/3
    - `bits_per_raw_sample` not 10/12
    - `idct_algo == FF_IDCT_AUTO`
  - Always binds clamped pixel helpers in LASX path.
- **Dependencies**:
  - `cpu.h`, `idctdsp_loongarch.h`, `xvididct.h`.
- **Integration role**:
  - Chooses whether LASX simple IDCT is safe/appropriate for current decode settings.
- **Risks**:
  - Condition matrix is codec-policy sensitive; wrong guard can regress quality or correctness on unsupported bit-depth/lowres paths.
- **Study notes**:
  - Cross-check with generic IDCT fallback behavior and bit-depth handling in core codec pipeline.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/idctdsp_lasx.c`

- **Purpose**: LASX implementations for clamped pixel writeback helpers used around IDCT output.
- **Important symbols/config**:
  - `ff_put_pixels_clamped_lasx`
  - `ff_put_signed_pixels_clamped_lasx` (adds 128 bias before clip)
  - `ff_add_pixels_clamped_lasx` (adds residual block to destination then clips)
- **Dependencies**:
  - `idctdsp_loongarch.h`, `loongson_intrinsics.h`.
- **Integration role**:
  - Utility routines wired by `idctdsp_init_loongarch.c` and used in MPEG-style decode reconstruction.
- **Risks**:
  - Hard-coded 8x8 block layout assumptions; misuse on different block sizes would be invalid.
  - Lane packing/shuffle patterns are dense and easy to break with small edits.
- **Study notes**:
  - Verify store order against raster rows (`xvstelm_d` pattern writes 8 rows with stride hops).

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/idctdsp_loongarch.h`

- **Purpose**: Public declarations for LoongArch IDCT and clamped pixel helper functions.
- **Important symbols/config**:
  - Declares `ff_simple_idct_*_lasx` and `ff_*pixels_clamped_lasx`.
- **Dependencies**:
  - `libavcodec/mpegvideo.h`.
- **Integration role**:
  - Shared header between IDCT init and implementations.
- **Risks**:
  - Tight coupling to ABI/signatures used in `IDCTDSPContext`; prototype drift would break function-pointer assignment.
- **Study notes**:
  - Minimal, straightforward interface header; no algorithmic logic here.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/loongson_asm.S`

- **Purpose**: Central macro toolkit for LoongArch assembly in FFmpeg (function scaffolding, stack helpers, register aliases, SIMD synth/custom macros).
- **Important symbols/config**:
  - Version macros: `LML_VERSION_MAJOR/MINOR/MICRO`.
  - Structural macros: `function/endfunc`, `alloc_stack/clean_stack`, `const/endconst`.
  - Alias tables for GPR/FPR/LSX/LASX registers.
  - Instruction synthesis macros (`vdp2*`, `vdp2add*`, `clip*`, etc.).
  - Large set of transpose/butterfly/load helper macros for LSX/LASX.
- **Dependencies**:
  - Consumed by LoongArch asm sources across codec modules.
- **Integration role**:
  - Shared low-level DSL reducing repetition and normalizing vector patterns.
- **Risks**:
  - Macro changes have wide blast radius across many files.
  - Debugging macro-expanded assembly can be difficult.
- **Study notes**:
  - Learn this file first before auditing `.S` kernels; many operations are semantic wrappers around multi-instruction sequences.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/simple_idct_lasx.c`

- **Purpose**: LASX implementation of “simple IDCT” core and its put/add variants for 8x8 blocks.
- **Important symbols/config**:
  - Core macros:
    - `LASX_TRANSPOSE4x16`
    - `LASX_IDCTROWCONDDC` (row pass with DC-only short-circuit via mask/select)
    - `LASX_IDCTCOLS` (column pass)
  - Exported functions:
    - `ff_simple_idct_lasx`
    - `ff_simple_idct_put_lasx`
    - `ff_simple_idct_add_lasx`
  - Uses constant table packed in `w1` vector and shifts/rounding stages.
- **Dependencies**:
  - `loongson_intrinsics.h`, `idctdsp_loongarch.h`.
- **Integration role**:
  - High-throughput IDCT backend selected by `idctdsp_init_loongarch.c` for eligible 8-bit decode settings.
- **Risks**:
  - Extremely macro-dense and register-heavy; algorithm intent is obscured.
  - DC-fastpath selection logic depends on precise lane extraction/or-reduction correctness.
- **Study notes**:
  - Map code to classic 2-pass IDCT structure: transpose → row transform → transpose → column transform → scale/pack.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vc1dsp_init_loongarch.c`

- **Purpose**: Runtime dispatcher wiring LASX VC-1 DSP kernels into `VC1DSPContext`.
- **Important symbols/config**:
  - `ff_vc1dsp_init_loongarch(VC1DSPContext *dsp)`
  - Assignment macros: `FN_ASSIGN`, `FN_ASSIGN_V`, `FN_ASSIGN_H`.
  - Binds inverse transforms (`8x8`, `4x8`, `8x4`, `4x4`, including DC-only) and mspel/chroma MC variants.
- **Dependencies**:
  - `cpu.h`, `attributes.h`, `vc1dsp.h`, `vc1dsp_loongarch.h`.
- **Integration role**:
  - Central LoongArch VC-1 optimization activation point (LASX gated).
- **Risks**:
  - Table-index math in macro assignments (`X+4*Y`) is compact but error-prone if expanded set changes.
  - Missing one mapping silently degrades to slower generic paths for that submode.
- **Study notes**:
  - Good candidate for automated table-coverage tests against expected 4x4 subpel matrix entries.

