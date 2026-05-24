# Research: sources/virtualization-containers/qemu/target/arm/tcg/neon-shared.decode

Source group: `group-036689-0b018c8cc5ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/mve_helper.c`
- **Purpose:** Main TCG helper implementation for ARM M-profile Vector Extension (MVE/Helium) execution semantics in QEMU.
- **Key symbols/config:** `mve_eci_mask()`, `mve_element_mask()`, `mve_advance_vpt()` define beat/lane activity (ECI, VPT, tail predication). `mergemask*()` + `_Generic mergemask` centralize predicated lane writes.
- **Implementation style:** Extremely macro-driven (`DO_VLDR*`, `DO_VSTR*`, `DO_1OP*`, `DO_2OP*`, saturating, scalar, long/narrow/widen, FP, comparisons), generating a large helper surface with consistent predication/flag behavior.
- **Dependencies:** `CPUARMState`, MMU load/store helpers (`cpu_ld*_mmu`, `cpu_st*_mmu`), SoftFloat (`float16/32_*`, `float_status`), vector internals (`expand_pred_b`, lane index macros `H1/H2/H4/H8`), crypto carryless multiply (`clmul_*`).
- **Integration role:** Backend execution layer called by translated MVE ops (`HELPER(mve_...)`), including memory, integer, saturating, reduction, FP, predicate-producing ops, and VPR/FPSR/QC updates.
- **Risks:** Predication/ECI interactions are subtle; saturating flag propagation often depends on specific mask bits; macro expansion reduces readability/debuggability; FP helpers must avoid flag updates for masked lane-byte0 paths (handled via scratch `float_status`, easy to regress).
- **Study notes:** Start by tracing mask lifecycle (`mve_element_mask` -> per-lane loops -> `mve_advance_vpt`), then group helpers by family (loads/stores, integer ALU, saturating, FP, compare/predicate writes).  

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/neon-dp.decode`
- **Purpose:** Decodetree spec for AArch32 NEON data-processing instruction encodings (A32 form; T32 caller pre-transforms when needed).
- **Key symbols/config:** Register field extractors `%vm_dp/%vn_dp/%vd_dp`; format records (`&3same`, `&2reg_shift`, `&2misc`, `&3diff`, `&2scalar`); pattern aliases (`@...`); helper transforms like `%3same_fp_size`, `%neon_rshift_i*`.
- **Coverage:** 3-reg same ops, shifted immediates, modified-immediate one-reg ops, 2-reg misc, crypto, FP, long/different-length ops, and scalar-by-vector forms.
- **Integration role:** Input to `scripts/decodetree.py`, which generates decoder tables that dispatch to `trans_*` logic and then TCG/helper execution paths.
- **Risks:** Pattern overlap/order sensitivity; “size!=0b11” subgroup relies on trans functions rejecting invalid `size==3`; shift ops use reversed vn/vm mapping (`@3same_rev`) and are easy to mishandle if refactored.
- **Study notes:** Read by grouping comments first; they encode architectural intent and explain why some decode-time operand remaps exist.

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/neon-ls.decode`
- **Purpose:** Decodetree spec for AArch32 NEON load/store encodings (A32 form corresponding to transformable T32 forms).
- **Key symbols/config:** `%vd_dp` register map; top-level patterns `VLDST_multiple`, `VLD_all_lanes`, `VLDST_single`; stride helpers `%imm1_5_p1`, `%imm1_6_p1`.
- **Coverage:** Multi-structure loads/stores, broadcast-to-all-lanes loads, and single-structure lane load/store variants with size/stride/alignment fields.
- **Integration role:** Decoder front-end for NEON memory ops; extracted fields feed translation logic for lane arrangement and addressing/writeback behavior.
- **Risks:** Compact bit-patterns with overloaded fields (`n`, `reg_idx`, `align`, `stride`) are error-prone; wrong stride/align decode causes silent lane-placement bugs.
- **Study notes:** Keep an explicit mapping table of `size` + `reg_idx` + `stride` per `VLDST_single` line when debugging lane index issues.

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/neon-shared.decode`
- **Purpose:** Decodetree spec for NEON encodings shared between A32 and T32.
- **Key symbols/config:** Dual register extractors for DP/SP forms (`%vm_dp/%vm_sp` etc.); `%vcadd_size` conversion; scalar index/rm extract helpers (`%vfml_scalar_q0_rm`, `%vfml_scalar_q1_index`).
- **Coverage:** Complex arithmetic (`VCMLA`, `VCADD`), dot-product families (`VSDOT/VUDOT/...` + scalar forms), FP16/BF16 mixed multiply-accumulate (`VFML`, `VFMA_b16`) and matrix-multiply-like ops (`VSMMLA` etc.).
- **Integration role:** Shared decode path for newer NEON extensions, reducing duplication across ISA states.
- **Risks:** Q-dependent field interpretation (index vs rm) is fragile; size conversion semantics differ from other decode files and can be misapplied.
- **Study notes:** Validate each scalar form against field extraction macros; many correctness bugs here are index-lane selection mistakes.

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/neon_helper.c`
- **Purpose:** Core NEON helper implementation file (legacy packed-32 helpers plus gvec helpers) for arithmetic, shifts, saturating ops, narrow/widen, permutations, and FP compares.
- **Key symbols/config:** Macro framework (`NEON_TYPE*`, `NEON_UNPACK/PACK`, `NEON_VOP*`, `NEON_GVEC_VOP*`), saturation signaling via `SET_QC()`, endian-dependent struct layout for lane ordering.
- **Dependencies:** `CPUARMState`, SoftFloat, `vec_internal` shift/sat helpers (`do_sqrshl_*`, `do_uqrshl_*`, `do_suqrshl_*`), gvec descriptor helpers (`simd_oprsz`, `simd_data`, `clear_tail`).
- **Integration role:** Execution backend for decoded NEON instructions across AArch32/AArch64 translation paths; includes some SME2-oriented gvec helper variants.
- **Risks:** Heavy macro metaprogramming and manual bit packing can hide lane-order bugs; QC flag behavior must match architectural per-lane saturation; endian-conditioned vector structs require careful auditing.
- **Study notes:** Separate “old 32-bit packed helpers” from “gvec helpers” while reading; verify shared primitives (`do_*qrshl*`) first because many ops layer on them.

### FILE: `sources/virtualization-containers/qemu/target/arm/tcg/op_addsub.c.inc`
- **Purpose:** Include-template that generates ARMv6 integer SIMD add/sub helper families via macro specialization.
- **Key symbols/config:** Template macros `PFX`, `ADD16/ADD8/SUB16/SUB8`, optional `ARITH_GE`; GE plumbing via `GE_ARG`, `DECLARE_GE`, `SET_GE`; generated helpers include `add16/add8/sub16/sub8/subaddx/addsubx`.
- **Dependencies:** Requires includer to predefine arithmetic semantics macros and naming prefix; uses QEMU `HELPER()`/`glue()` macro infrastructure.
- **Integration role:** Code reuse mechanism to instantiate multiple operation variants (with/without GE side effects) without duplicating function bodies.
- **Risks:** Include-order/macro-hygiene sensitive; incorrect macro definitions silently generate wrong arithmetic/GE behavior; debugging generated variants is nontrivial.
- **Study notes:** Find includer sites to understand concrete instantiations; this file alone is a template, not the full semantic definition.

