# Research: sources/virtualization-containers/qemu/target/arm/tcg/vfp-uncond.decode

Source group: `group-036695-4f6098938c4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/vec_helper.c`

- **Purpose**: Main TCG helper implementation for ARM AdvSIMD/SVE/SME vector semantics (integer, floating-point, polynomial, dot/matrix, lookup, saturating/rounding, indexed forms).
- **Key symbols/config**:
  - Predicate expansion tables: `expand_pred_b_data`, `expand_pred_h_data`.
  - Core saturating multiply-high family: `do_sqrdmlah_{b,h,s,d}` plus many `HELPER(...)` wrappers for Neon/SVE2 (including indexed forms).
  - Heavy macro generation (`DO_DOT`, `DO_2OP`, `DO_3OP`, `DO_MULADD`, `DO_SAT`, etc.) to stamp out per-type/per-op helpers.
  - FPCR-dependent behavior paths (`FPCR_AH`, `FPCR_FZ16`, `FPCR_EBF`) for NaN/sign/rounding semantics.
- **Dependencies**:
  - `vec_internal.h` (`H1/H2/H4/H8`, `clear_tail`, helper macros/prototypes).
  - Softfloat APIs (`float16/32/64_*`, muladd flags, exception behavior).
  - `qemu/int128.h` for 128-bit integer math; `crypto/clmul.h` for carry-less multiply.
  - TCG vector descriptor utilities: `simd_oprsz(desc)`, `simd_maxsz(desc)`, `simd_data(desc)`.
- **Integration role**:
  - Runtime execution side of decoded/translated vector instructions; translator emits calls into these `HELPER(...)` symbols.
  - Unifies A32/A64 Neon, SVE2, and some SME2 behavior in one execution layer.
- **Risks/edge cases**:
  - Macro density and repeated templates make review/debug harder and can hide subtle per-width differences.
  - Correctness depends on segment semantics (per-128-bit behavior for indexed ops), endianness fixups, and overlap-safe access patterns.
  - Saturation/QC handling differs by ISA path (Neon updates QC, some SVE paths intentionally discard saturation flag).
  - FP exception/NaN behavior is highly mode-sensitive; AH/EBF/FZ interactions are easy regression points.
- **Study notes**:
  - Read by operation families (saturating multiply, dot/mmla, FP complex ops, conversions, LUT/polynomial) rather than top-to-bottom.
  - Track descriptor bit usage (`SIMD_DATA_SHIFT` fields) for each helper family.
  - Validate any change against both little-/big-endian indexing macros and per-segment indexing rules.

---

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/vec_helper64.c`

- **Purpose**: AArch64-focused vector helper extensions split from the main file; adds ops not shared with older paths.
- **Key symbols/config**:
  - Extra FP helpers via `DO_3OP`: `gvec_fdiv_*`, `gvec_fmulx_*`, `gvec_recps_*`, `gvec_rsqrts_*`, and AH variants.
  - Indexed FMULX variants via `DO_FMUL_IDX`.
  - Polynomial helpers: `sve2_pmull_h`, `sve2_pmull_d`.
  - `simd_tblx` implements A64 TBL/TBX table-lookup with register-wrap behavior.
- **Dependencies**:
  - `vec_internal.h` macro generators and tail clearing.
  - A64/SME/SVE helper headers: `helper-a64.h`, `helper-sme.h`, `helper-sve.h`.
  - `clmul` helpers for polynomial multiply.
- **Integration role**:
  - Supplies helper symbols expected by A64 translator for AdvSIMD/SVE2 operations that are architecture- or feature-specific.
- **Risks/edge cases**:
  - `simd_tblx` must handle overlap (`vd` as input source) and table wrap `(rn + offset) % 32`; both are correctness-sensitive.
  - Descriptor field packing for `table_len` and mode bits is compact and brittle if decode contracts change.
- **Study notes**:
  - Compare one-for-one with `vec_helper.c` families to see what is intentionally 64-bit-only.
  - For TBL/TBX debugging, focus on index bounds and host-endian byte lane macro `H1`.

---

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/vec_internal.h`

- **Purpose**: Shared internal utilities/macros for ARM vector helper C files.
- **Key symbols/config**:
  - Endianness lane-index adapters: `H1`, `H1_2`, `H1_4`, `H2`, `H4`, `H8`.
  - Predicate expansion APIs: `expand_pred_b/h` extern tables.
  - Generic tail zeroing: `clear_tail`.
  - Inline shift/saturation cores: `do_sqrshl_*`, `do_uqrshl_*`, `do_suqrshl_*`, rounding shifts.
  - Shared prototypes for `do_sqrdmlah_*`, `is_ebf`, `bfdotadd*`; helper macros (`DO_3OP`, `DO_3OP_PAIR`, `DO_FMUL_IDX`).
  - Predicate-as-counter decode helper: `decode_counter`.
- **Dependencies**:
  - Softfloat types/functions; CPUARMState forward declaration; common bit helpers (`extract32`, `deposit64`, etc.) from QEMU core headers.
- **Integration role**:
  - Contract layer between vector helper implementation files; centralizes semantics-sensitive utilities to reduce duplication.
- **Risks/edge cases**:
  - Endian fixup macros are foundational; misuse causes silent lane misindexing.
  - Inline saturating/rounding helpers encode ARM corner semantics; small edits can break many ops.
  - Uses GNU-style pointer arithmetic on `void *` in some helpers/macros (QEMU coding style assumption).
- **Study notes**:
  - Treat this as the semantic “glue” file; learn these primitives first before reading large helper bodies.
  - `decode_counter()` is key for understanding predicate-counter instructions without materializing full predicate bitmasks.

---

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/vfp-uncond.decode`

- **Purpose**: Decodetree spec for **unconditional** AArch32/T32 VFP encodings.
- **Key symbols/config**:
  - Register field definitions with SP/DP bit-order differences: `%vm_*`, `%vn_*`, `%vd_*`.
  - Pattern groups for `VSEL`, `VMAXNM/VMINNM`, `VRINT`, rounding-mode `VCVT`, `VMOVX`, `VINS`.
  - Uses `sz` and other extracted fields to route translation behavior.
- **Dependencies**:
  - Processed by `scripts/decodetree.py`; consumed by translator generation.
- **Integration role**:
  - Declarative decode front-end feeding translator functions that eventually call helper C routines.
- **Risks/edge cases**:
  - Pattern overlap with Neon space is explicitly noted; decode ordering/contracts matter.
  - Legality checks for DP register availability and D16-D31 support are delegated to translator logic (not encoded here).
- **Study notes**:
  - Read comments at top first; they define architectural boundaries and where validation must occur.

---

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/vfp.decode`

- **Purpose**: Decodetree spec for **conditional** AArch32/T32 VFP instruction set subset.
- **Key symbols/config**:
  - Same SP/DP register-field assembly model plus extra fields (`%vmov_idx_*`, `%vmov_imm`, `%vcvt_fix_op`).
  - Broad coverage: register transfer, load/store (single/multiple), 3-reg arithmetic, fused ops, compares, conversions, rounding, fixed-point conversions.
  - Uses aliases/templates like `@vfp_dnm_s`, `@vfp_dm_dd` to reduce repetition.
- **Dependencies**:
  - `decodetree.py` generation pipeline and translator handlers.
- **Integration role**:
  - Primary declarative map from binary encoding space to VFP translator entry points in TCG.
- **Risks/edge cases**:
  - Multiple comments identify intentional split patterns to avoid overlap with AdvSIMD encodings; fragile if new patterns are inserted incorrectly.
  - Some VMOV forms intentionally include Neon-adjacent cases, so translator-side disambiguation is critical.
- **Study notes**:
  - Best studied by opcode family blocks (data-processing, move/transfer, conversion) and with ARM ARM encoding tables side-by-side.

---

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/vfp_helper.c`

- **Purpose**: Core scalar VFP/FP helper implementation and FP environment control for ARM in TCG.
- **Key symbols/config**:
  - FP behavior profiles: `arm_set_default_fp_behaviours`, `arm_set_ah_fp_behaviours`.
  - Exception synchronization/mapping: `vfp_get_fpsr_from_host`, `vfp_clear_float_status_exc_flags`, `vfp_set_fpcr_to_host`.
  - Scalar arithmetic/conversion helper families generated via macros (`VFP_BINOP`, `FLOAT_CONVS`, fixed-point conversion macros).
  - Reciprocal/rsqrt estimate engines (`recpe_*`, `rsqrte_*`) with ARM-specified approximation algorithms and RPRES path.
  - Rounding and JavaScript conversion helpers (`fjcvtzs`, `vjcvt`, `frint32/64_*`).
- **Dependencies**:
  - `softfloat` for arithmetic/flags; CPU feature/internals headers for architectural state and trap behavior.
- **Integration role**:
  - Backend for scalar VFP instruction translation and shared numeric helpers used by vector helper code paths.
  - Central place where FPCR/FPSR architectural semantics are reflected into host-side `float_status` objects.
- **Risks/edge cases**:
  - Very high sensitivity to FP exception-flag lifetime and synchronization ordering when FPCR bits change.
  - AH/FZ/FIZ/Default-NaN interactions are subtle and architecture-state dependent (A32 vs A64).
  - Approximation routines must remain bit-accurate to ARM pseudocode; integer algorithm tweaks can break conformance.
- **Study notes**:
  - Follow control flow around `vfp_set_fpcr_to_host()` first; it explains most runtime semantic pivots.
  - For numerical helpers, focus on special-case handling order (NaN/Inf/zero/denormal) before approximation math.

