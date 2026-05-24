# Research: sources/multimedia/ffmpeg/libavcodec/vvc/filter_template.c

Source group: `group-023471-70e3eb19a047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vvc/dec.h`
- **Purpose**: Central decoder-state header for VVC in FFmpeg; defines frame, slice, DPB, and per-frame scratch/layout structures used across decode stages.
- **Important symbols/config**:
  - Plane/reference constants: `LUMA/CHROMA/CB/CR/JCBCR`, `L0/L1`, `MIN_TU_LOG2`, `MIN_PU_LOG2`.
  - Core state structs: `VVCRefPic`, `RefPicList{,Tab}`, `VVCFrame`, `SliceContext`, `VVCFrameContext`, `VVCContext`.
  - `VVCFrameContext::tab` holds most per-picture CTU/TU/CU arrays (QP, MVs, deblock/SAO/ALF params, coeff buffers, IBC buffers, etc.).
- **Dependencies**: FFmpeg frame/types (`AVFrame`, `VideoDSPContext`, threading/executor), VVC param sets/SEI (`ps.h`, `sei.h`), DSP API (`dsp.h`), H.274 hash.
- **Integration role**: Shared contract between parser/CTU decode/recon/inter-intra/filter/DSP; ownership and ref-count comments (`RefStruct reference`) indicate lifecycle expectations.
- **Risks**:
  - Heavy pointer-based scratch tables are easy to mis-size/mis-index.
  - Cross-thread/frame lifetime issues if `RefStruct` ownership conventions are broken.
  - Many arrays indexed in min-CB/min-TU/min-PU spaces; wrong grid conversion can silently corrupt state.
- **Study notes**: Start here to map data flow; trace how `VVCFrameContext::tab` fields are written in CTU decode and consumed in `intra.c`, `inter.c`, `filter.c`.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/dsp.c`
- **Purpose**: DSP bootstrap unit; compiles bit-depth-specialized template code and wires function tables.
- **Important symbols/config**:
  - `vvc_sad()` for DMVR matching cost.
  - `unpack_mip_info()` helper for packed MIP flags.
  - Includes `dsp_template.c` three times for `BIT_DEPTH` 8/10/12.
  - `ff_vvc_dsp_init()` chooses generic C funcs by bit depth, then overlays arch-specific optimizations (`aarch64/riscv/x86`).
- **Dependencies**: `dsp.h`, CTU/ITX headers, architecture feature macros.
- **Integration role**: Single entry that populates `VVCDSPContext` used by inter/intra/filter pipelines.
- **Risks**:
  - Bit-depth dispatch mistakes degrade quality or crash.
  - Arch override ordering matters (must not leave null function pointers).
- **Study notes**: Verify each sub-context init (`inter/intra/itx/lmcs/lf/sao/alf`) is populated for all target depths.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/dsp.h`
- **Purpose**: Public VVC DSP ABI: function-pointer layouts for all prediction, transform, and filtering kernels.
- **Important symbols/config**:
  - Enums: `VVCTxType`, `VVCTxSize`.
  - Context vtables: `VVCInterDSPContext`, `VVCIntraDSPContext`, `VVCItxDSPContext`, `VVCLMCSDSPContext`, `VVCLFDSPContext`, `VVCSAODSPContext`, `VVCALFDSPContext`, wrapped by `VVCDSPContext`.
  - Init APIs: generic + arch-specific init functions.
- **Dependencies**: forward decls for `VVCLocalContext`, `SAOParams`; VVC constants from included headers at compile sites.
- **Integration role**: Decouples algorithmic control code (`inter.c`, `intra.c`, `filter.c`) from pixel-kernel implementations/templates/asm.
- **Risks**:
  - Multi-dimensional tables (`put[...]`) are index-sensitive; invalid width/log2 assumptions can misdispatch.
  - ABI drift between header and template init code can leave uninitialized entries.
- **Study notes**: Use this as the checklist when auditing kernel coverage and SIMD parity.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/dsp_template.c`
- **Purpose**: Bit-depth-templated core inverse-transform/residual ops and ITX context initialization.
- **Important symbols/config**:
  - Kernels: `add_residual`, `pred_residual_joint`, `transform_bdpcm`, `adaptive_color_transform`.
  - `ff_vvc_itx_dsp_init` maps transform types/sizes to `ff_vvc_inv_*` 1D kernels.
- **Dependencies**: `bit_depth_template.c`, decoder state (`dec.h`), coefficient/scan data (`data.h`), plus included inter/intra/filter templates.
- **Integration role**: Builds per-bit-depth implementations that `dsp.c` registers.
- **Risks**:
  - Shift/clip logic is bit-depth-sensitive; wrong constants produce banding/overflow.
  - Function-table mapping mistakes for tx-size/type directly break reconstruction fidelity.
- **Study notes**: Cross-check transform registration against VVC-supported sizes and mode constraints.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/filter.c`
- **Purpose**: High-level in-loop filter orchestration for SAO, deblock, ALF, and LMCS at CTU level.
- **Important symbols/config**:
  - QP threshold tables: `tctable`, `betatable`.
  - Boundary logic: virtual boundaries, slice/tile/subpicture crossing checks.
  - Deblock pipeline: boundary strength derivation (`boundary_strength`, `deblock_bs`), max filter lengths, vertical/horizontal pass.
  - SAO/ALF border-copy and edge-extension machinery (`*_copy_*`, `*_prepare_buffer`, subblock splitting for VB).
- **Dependencies**: `ctu.h`, `data.h`, `refs.h`, DSP funcs from `fc->vvcdsp.*`.
- **Integration role**: Consumes CTU metadata from `VVCFrameContext::tab` and invokes DSP kernels to mutate reconstructed frame in-place.
- **Risks**:
  - Very high boundary-condition complexity (tiles/slices/subpics/VB/wrap) is regression-prone.
  - Multiple coordinate spaces (pixel, min-TU, CTU raster) can cause off-by-one/array-index bugs.
  - Temporary buffer stride/padding assumptions are strict.
- **Study notes**: Test with streams that stress virtual boundaries, multiple tiles/subpictures, palette/IBC, and chroma formats.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/filter.h`
- **Purpose**: Public API for VVC filtering stages.
- **Important symbols/config**:
  - Exports: `ff_vvc_lmcs_filter`, `ff_vvc_deblock_bs`, `ff_vvc_deblock_vertical`, `ff_vvc_deblock_horizontal`, `ff_vvc_sao_filter`, `ff_vvc_sao_copy_ctb_to_hv`, `ff_vvc_alf_copy_ctu_to_hv`, `ff_vvc_alf_filter`.
- **Dependencies**: `dec.h` (for `VVCLocalContext` and shared state types).
- **Integration role**: Called by decode pipeline scheduler around CTU reconstruction.
- **Risks**: Header guard comment ends with `AVCODEC_VVC_CTU_H` (comment-only mismatch, not functional).
- **Study notes**: API is CTU-scoped; ordering with reconstruction/inter prediction is crucial.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/filter_template.c`
- **Purpose**: Bit-depth-templated DSP kernels for LMCS, deblock (luma/chroma), SAO dispatch init, ALF (including classification and coeff/clip reconstruction).
- **Important symbols/config**:
  - ALF kernels: `alf_filter_luma/chroma/cc`, `alf_classify`, `alf_recon_coeff_and_clip`.
  - Deblock kernels: strong/weak/large luma, chroma variants, LADF level.
  - Init wiring: `ff_vvc_lmcs_dsp_init`, `ff_vvc_lf_dsp_init`, `ff_vvc_sao_dsp_init`, `ff_vvc_alf_dsp_init`.
- **Dependencies**: Shared H26x templates (`h2656_sao_template.c`, `h2656_deblock_template.c`), VVC constants/macros from surrounding template context.
- **Integration role**: Implements the function pointers declared in `dsp.h` and called by `filter.c`.
- **Risks**:
  - Macro-heavy pixel neighborhood logic is hard to reason about and easy to break.
  - Bit-depth scaling/shift and clipping paths are numerically fragile.
  - ALF classification loops are compute-heavy; perf regressions likely if touched.
- **Study notes**: Validate outputs with objective metrics (PSNR/bitexact checks) after any refactor.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/inter.c`
- **Purpose**: High-level inter prediction control flow, including uni/bi prediction, affine/PROF, DMVR, BDOF, GPM, CIIP mixing, and RPR-scaled references.
- **Important symbols/config**:
  - Edge emulation and wraparound handling (`emulated_edge*`).
  - Weighted prediction derivation (`derive_weight_uni`, `apply_averaging`).
  - Scaled reference math for RPR (`scaled_ref_pos_and_step`, `mc_*_scaled`).
  - Refinements: DMVR SAD search + parametric refine, BDOF gate, PROF application.
  - Mode dispatch: regular vs affine vs GPM, plus CIIP integration.
- **Dependencies**: `data.h`, `mvs.h`, `refs.h`, DSP via `fc->vvcdsp.inter` and `fc->vdsp`.
- **Integration role**: Generates inter predictors into frame buffers (or temps) before residual add/reconstruction completion.
- **Risks**:
  - Complex motion/boundary math (fractional precision, scaling, wrap) has high bug surface.
  - DMVR/BDOF/PROF interactions are mode-conditional and easy to mis-sequence.
  - Invalid/missing refs must be guarded (`pred_get_refs`), else hard failures.
- **Study notes**: Focus on motion-vector precision domains and when paths use 16-bit temp vs direct uni writes.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/inter.h`
- **Purpose**: External inter-prediction API.
- **Important symbols/config**:
  - `ff_vvc_predict_inter()` for CTU-wide inter blocks.
  - `ff_vvc_predict_ciip()` for CIIP block prediction.
- **Dependencies**: `ctu.h` for `VVCLocalContext`.
- **Integration role**: Invoked from reconstruction/decode pipeline when CU mode indicates inter/CIIP.
- **Risks**: Minimal in header; correctness depends on call ordering with neighbor availability and LMCS.
- **Study notes**: `ff_vvc_predict_ciip` is specialized and assumes `ciip_flag`.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/inter_template.c`
- **Purpose**: Bit-depth-templated inter DSP kernels: interpolation (including scaled), weighted averaging, CIIP/GPM blend, DMVR interpolation, PROF/BDOF math.
- **Important symbols/config**:
  - Scaled MC core: `put_scaled`, `put_uni_*_scaled`, `put_uni_*_w_scaled`.
  - Blending: `avg`, `w_avg`, `put_ciip`, `put_gpm`.
  - Refinement helpers: `fetch_samples`, `bdof_fetch_samples`, `apply_prof*`, `apply_bdof`.
  - DMVR kernels: `dmvr`, `dmvr_h`, `dmvr_v`, `dmvr_hv`.
  - Init: `ff_vvc_inter_dsp_init` fills full function table.
- **Dependencies**: H26x inter template include, filter tables/constants from VVC data headers, `vvc_sad` (from `dsp.c` unit scope).
- **Integration role**: Compute kernels used by `inter.c` control logic.
- **Risks**:
  - Large stack temp arrays (`tmp_array`, gradients) require careful bounds assumptions.
  - Multiple rounding domains (10-bit internal, bit-depth rescaling) can produce subtle mismatches.
  - Macro-generated dispatch wiring must stay consistent with `dsp.h` dimensions.
- **Study notes**: Good target for SIMD parity checks against C reference outputs.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/intra.c`
- **Purpose**: Intra-side reconstruction pipeline: intra prediction, inverse transform/dequant, residual add, plus IBC and palette modes.
- **Important symbols/config**:
  - ILFNST flow (`derive_ilfnst_pred_mode_intra`, `ilfnst_transform`).
  - Transform type selection (`derive_transform_type`) and ITX execution (`itx_2d`, `itx_1d`, BDPCM).
  - Dequant/scaling matrix handling (`derive_qp`, `derive_scale`, `derive_scale_m`, `dequant`).
  - Chroma LMCS scaling and ACT (`lmcs_scale_chroma`, `adaptive_color_transform` call).
  - CTU reconstruct driver `ff_vvc_reconstruct`, plus IBC virtual buffer fill/copy and palette reconstruction.
- **Dependencies**: `inter.h` (CIIP call), `itx_1d.h`, VVC tables/data, DSP contexts (`intra`, `itx`, `lmcs`).
- **Integration role**: Final CU reconstruction stage after syntax decode and (for inter CUs) prediction buffers are prepared.
- **Risks**:
  - Many mode-dependent branches (ISP/ACT/LFNST/MTS/TS/JCBCR) can regress edge cases.
  - Scaling-matrix APS absence handling logs warning and falls back; may hide stream issues.
  - IBC wrap math and virtual buffer indexing are sensitive to chroma subsampling.
- **Study notes**: For debugging artifacts, trace per-TU order: `predict_intra` → `dequant/itx` → `lmcs/act` → `add_residual`.

---

### `sources/multimedia/ffmpeg/libavcodec/vvc/intra.h`
- **Purpose**: Intra/reconstruction public APIs and shared intra utility declarations.
- **Important symbols/config**:
  - Main entry: `ff_vvc_reconstruct`.
  - Utility exports used by intra templates (`ff_vvc_get_top_available`, angle derivations, wide-angle mapping, palette scale derivation).
- **Dependencies**: `ctu.h` types.
- **Integration role**: Bridge between CTU decode control and intra prediction/template helpers.
- **Risks**: Utility API surface is broad; signature drift between template users and implementation would be easy to miss.
- **Study notes**: Keep aligned with `intra_template` expectations for availability/pred-angle helpers.

