# Research: sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzicfiss.c.inc

Source group: `group-036758-244c0fa2c360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvv.c.inc`
- **Purpose:** Core RVV translator for QEMU RISC-V target. It validates vector instruction legality (ISA bits, SEW/LMUL/EMUL, overlap/alignment/mask rules) and emits TCG/GVEC/helper calls for loads/stores, integer/fixed/fp ops, reductions, masks, permutation, gather/compress, moves, and type conversions.
- **Important symbols/config:**
  - Capability gates: `require_rvv`, `require_rvf`, `require_rvfmin`, `require_scale_rvf`, `require_scale_rvfmin`, `vext_check_isa_ill`.
  - Legality helpers: `is_overlapped`, `require_vm`, `require_nf`, `require_align`, `require_noover`, `vext_check_*`.
  - Descriptor/layout: `vreg_ofs`, `MAXSZ`, `vext_get_emul`, `FIELD_DP32(..., VDATA, ...)`, `simd_desc(...)`.
  - Macro generators: `GEN_VEXT_TRANS`, `GEN_OPIVV_*`, `GEN_OPIVX_*`, `GEN_OPFV*`, widening/narrowing macro families.
- **Dependencies:**
  - TCG/GVEC APIs (`tcg_gen_*`, `tcg_gen_gvec_*`), helper symbols (`gen_helper_*`), CPU state fields (`CPURISCVState`, `cpu_vl`, `cpu_vstart`, `cpu_fpr`, etc.).
  - Shared decoder/context contracts in `DisasContext` (`sew`, `lmul`, `vill`, `vta`, `vma`, `vl_eq_vlmax`, extension booleans).
- **Integration role:** This is the primary RVV “policy + lowering” layer. Other RVV-adjacent translator files (e.g., vector crypto) reuse its generic check/emit utilities (`opivv_check`, `opivx_trans`, `do_opivi_gvec`, `MAXSZ`, overlap helpers).
- **Risks:**
  - High macro density and many near-duplicate patterns can hide subtle inconsistency bugs.
  - Overlap/EMUL legality is complex; regression risk is highest in widening/narrowing and indexed segment paths.
  - Fast paths (`vl_eq_vlmax`) vs helper fallbacks may diverge behavior if not kept aligned.
- **Study notes:**
  - Read in layers: legality helpers -> common trans backends (`opivx_trans`, `opivi_trans`, `ldst_*_trans`) -> macro-generated instruction families.
  - Track where `finalize_rvv_inst`, `mark_vs_dirty`, `gen_set_rm(_chkfrm)` are mandatory side-effect boundaries.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvvk.c.inc`
- **Purpose:** Translator for RVV crypto extensions (Zvbc/Zvbb/Zvkb/Zvkned/Zvknh/Zvksh/Zvkg/Zvksed), layered on top of RVV infrastructure.
- **Important symbols/config:**
  - Extension checks: `ext_zvbc`, `ext_zvbb`, `ext_zvkb`, `ext_zvkned`, `ext_zvknha`, `ext_zvknhb`, `ext_zvksh`, `ext_zvkg`, `ext_zvksed`.
  - Element-group-size guards via `ZV* _EGS` constants and `gen_helper_egs_check`.
  - Macro adapters (`GEN_VV_MASKED_TRANS`, `GEN_V_UNMASKED_TRANS`, etc.) that bind checks to helper calls.
- **Dependencies:** Reuses many shared RVV routines from `trans_rvv.c.inc` (`opivv_check`, `opivx_check`, `opivx_trans`, `do_opivv_gvec`, `MAXSZ`, overlap/alignment helpers).
- **Integration role:** Adds crypto/vector-specialized instruction translation while preserving RVV legality model and descriptor format (`VDATA` fields).
- **Risks:**
  - Heavy reliance on shared RVV helpers means semantic drift if base checks change.
  - EGS checks only on partial-execution paths (`!vstart_eq_zero || !vl_eq_vlmax`); correctness depends on helper assumptions.
- **Study notes:** Compare each `*_check` function against the corresponding extension constraints; most instruction logic is boilerplate once check predicates are understood.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzabha.c.inc`
- **Purpose:** Implements Zabha byte/halfword AMO and AMOCAS translation gates.
- **Important symbols/config:** `REQUIRE_ZABHA`, `trans_amo*_{b,h}`, `trans_amocas_{b,h}`, `MO_SB`/`MO_SW` and aligned halfword CAS (`MO_ALIGN | MO_SW`).
- **Dependencies:** Generic AMO/CAS backends `gen_amo`, `gen_cmpxchg`; requires `REQUIRE_ZACAS` for CAS forms.
- **Integration role:** Thin extension-specific wrappers mapping instruction variants to existing atomic primitives.
- **Risks:** Mostly policy-only; main risk is memop flag mismatch (signed/unsigned/alignment semantics) if ISA details evolve.
- **Study notes:** Best read together with `trans_rvzacas.c.inc` and shared AMO helpers to verify width/alignment handling.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzacas.c.inc`
- **Purpose:** Implements Zacas compare-and-swap instructions for word/double/quad paths across RV32/RV64/RV128 contexts.
- **Important symbols/config:**
  - `REQUIRE_ZACAS`.
  - RV32 pair handling: `get_gpr_pair`, `gen_set_gpr_pair`, `gen_cmpxchg64`.
  - Instruction translators: `trans_amocas_w/d/q`.
- **Dependencies:** `gen_cmpxchg`, atomic TCG ops (`tcg_gen_atomic_cmpxchg_i64/i128`), ABI-width helpers (`get_ol`, `get_xl_max`, `REQUIRE_64BIT`).
- **Integration role:** Bridges architectural register-pair encodings and host TCG atomic widths.
- **Risks:**
  - Reserved odd-register encodings are manually checked; missing checks would corrupt architectural behavior.
  - RV32 pair split/merge is sensitive to sign-extension behavior and target width conditionals.
- **Study notes:** Trace per-XLEN path in `trans_amocas_d` first, then the RV32 pair machinery.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzalasr.c.inc`
- **Purpose:** Adds ZALASR load-acquire/store-release forms with explicit AQ/RL semantics.
- **Important symbols/config:** `REQUIRE_ZALASR`, `gen_load_acquire`, `gen_store_release`, AQ/RL validation, barriers `TCG_BAR_LDAQ`/`TCG_BAR_STRL`, optional `MO_ATOM_WITHIN16` via `ext_zama16b`.
- **Dependencies:** Standard load/store emitters, `decode_save_opc`, memory-order/barrier TCG ops.
- **Integration role:** Encodes memory-order semantics at translation time rather than via generic loads/stores.
- **Risks:** Barrier placement correctness is critical; wrong AQ/RL checks could silently weaken ordering.
- **Study notes:** Verify barrier-before/after ordering against spec wording per instruction class.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzawrs.c.inc`
- **Purpose:** Implements Zawrs wait-on-reservation instructions.
- **Important symbols/config:** `trans_wrs_sto`, `trans_wrs_nto`, `ext_zawrs`, clearing `load_res`, TB exit flow (`gen_update_pc`, `tcg_gen_exit_tb`), helper `gen_helper_wrs_nto`.
- **Dependencies:** Reservation state globals and exception helper path (system mode).
- **Integration role:** Models “may resume for any reason” behavior by quickly yielding control to main loop.
- **Risks:** Behavior is intentionally coarse; performance/forward-progress semantics depend on outer execution loop.
- **Study notes:** Focus on why TB exit is chosen as the implementation strategy and where exceptions are delegated.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzce.c.inc`
- **Purpose:** Implements compressed Zc* subsets (`Zcb`, `Zcmp`, `Zcmt`) including simple ALU/mem ops, push/pop/popret forms, and jump-table call/jump.
- **Important symbols/config:**
  - Gates: `REQUIRE_ZCB`, `REQUIRE_ZCMP`, `REQUIRE_ZCMT`.
  - Register-list decoder: `decode_push_pop_list`.
  - Stack ops: `trans_cm_push`, `gen_pop`, `trans_cm_pop*`.
  - Jump-table path: `trans_cm_jalt` with helper `gen_helper_cm_jalt`.
- **Dependencies:** Generic helpers (`gen_unary`, `gen_load/store`, `gen_arith`), privilege/CTR tracing helpers, endianness/memop utilities.
- **Integration role:** Adds compact encodings with nontrivial ABI-like save/restore semantics and optional control-transfer recording.
- **Risks:**
  - Push/pop register bitmap logic is fallthrough-heavy and easy to break.
  - Stack adjustment computation must match encoding rules exactly (alignment + immediate).
- **Study notes:** Validate `urlist -> bitmap -> stack_adj` pipeline first; then check control-flow (`cm_jalt`) and return instrumentation.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzcmop.c.inc`
- **Purpose:** Minimal Zcmop compressed may-be-op support.
- **Important symbols/config:** `REQUIRE_ZCMOP`, `trans_c_mop_n` returns success/no-op when extension enabled.
- **Dependencies:** Only extension config bit.
- **Integration role:** Placeholder semantics for architecturally defined “may-be operation” encoded instruction.
- **Risks:** None significant; intentionally a no-op.
- **Study notes:** Confirm decoder routes this encoding only through this gate.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzfa.c.inc`
- **Purpose:** Implements Zfa scalar FP additions (immediate FP constants, min/max-magnitude variants, rounding ops, compare variants, format moves/conversions).
- **Important symbols/config:**
  - Gates: `REQUIRE_ZFA`, plus `REQUIRE_EXT(RVF/RVD)` and `REQUIRE_ZFH`.
  - Constant tables: `fli_{s,d,h}_table`.
  - Helpers: `gen_helper_fminm_*`, `gen_helper_fround*`, `gen_helper_fcvtmod_w_d`, `gen_helper_fleq/fltq_*`.
- **Dependencies:** FPU enable/dirty tracking (`REQUIRE_FPU`, `mark_fs_dirty`), RM setup (`gen_set_rm`), FPR accessors.
- **Integration role:** Extends scalar FP translator surface without altering vector logic; integrates with existing FP helper math.
- **Risks:** Table correctness is crucial for `fli.*`; minor storage bugs propagate architecturally.
- **Study notes:** Check each instruction family by precision (`h/s/d`) and confirm required base FP extension dependencies.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzfh.c.inc`
- **Purpose:** Implements half-precision floating-point instruction translation (Zfh/Zfhmin/Zhinx variants, loads/stores, arithmetic, sign-inject, compare, convert, move).
- **Important symbols/config:**
  - Gates: `REQUIRE_ZFH`, `REQUIRE_ZHINX_OR_ZFH`, `REQUIRE_ZFHMIN_OR_ZFBFMIN`, `REQUIRE_ZFHMIN_OR_ZHINXMIN`.
  - Nan-box handling paths (`gen_nanbox_h`, `gen_check_nanbox_h`) and special zfinx handling in sign-inject ops.
- **Dependencies:** FP helpers (`gen_helper_*_h`), FPU status, rounding mode pipeline, base float/int conversion helpers.
- **Integration role:** Central half-precision scalar support across both classic FPR and integer-register-backed FP modes.
- **Risks:**
  - Zfinx vs non-zfinx paths differ in boxing/sign-extension semantics; easy source of subtle bugs.
  - Some ops set FPR via `gen_set_fpr_hs` and must remain consistent with NaN-box invariants.
- **Study notes:** Review `fsgnj*` implementations carefully; they encode nuanced nanboxing-preservation behavior.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzicbo.c.inc`
- **Purpose:** Implements cache block operations (`cbo.clean/flush/inval/zero`) for Zicbom/Zicboz.
- **Important symbols/config:** `REQUIRE_ZICBOM`, `REQUIRE_ZICBOZ`, helper dispatch (`gen_helper_cbo_*`).
- **Dependencies:** Address formation via `get_address`, env helpers doing the actual cache management effect.
- **Integration role:** Thin decode-to-helper bridge for cache-maintenance instructions.
- **Risks:** `cbo_clean` and `cbo_flush` both call `gen_helper_cbo_clean_flush`; behavior depends on helper-level distinction (or intentional aliasing).
- **Study notes:** Verify helper implementation semantics if you need architecturally distinct clean vs flush behavior.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzicfiss.c.inc`
- **Purpose:** Implements Zicfiss shadow-stack/control-flow-integrity instructions (`sspush`, `sspopchk`, `ssrdp`, `ssamoswap.{w,d}`).
- **Important symbols/config:**
  - Gate: `REQUIRE_ZICFISS`; runtime mode gate: `ctx->bcfi_enabled`.
  - Shadow stack pointer field: `CPURISCVState.ssp`.
  - Exception paths: software-check codes, `gen_helper_raise_exception`, `gen_helper_ssamoswap_disabled`.
- **Dependencies:** Privilege checks, special MMU index `SS_MMU_INDEX(ctx)`, atomic swap support (`A/ZAAMO`).
- **Integration role:** Security-sensitive extension layer interfacing architectural shadow-stack state with memory and exception machinery.
- **Risks:**
  - Incorrect privilege/enable checks can break isolation/security guarantees.
  - Uses `decode_save_opc(...ALWAYS_STORE_AMO)` in paths that can trap; unwind behavior is important.
- **Study notes:** Trace fail-paths first (`bcfi_disabled`, compare mismatch, M-mode access fault), then normal state updates.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzicond.c.inc`
- **Purpose:** Implements Zicond conditional-zero instructions (`czero.eqz`, `czero.nez`).
- **Important symbols/config:** `REQUIRE_ZICOND`, generic emitter `gen_czero` built on `tcg_gen_movcond_tl`.
- **Dependencies:** Shared logic wrapper `gen_logic`.
- **Integration role:** Small, pure-ALU extension with no helper calls.
- **Risks:** Low; semantics are straightforward and localized.
- **Study notes:** Good reference for compact extension style using one generic codegen primitive.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_rvzimop.c.inc`
- **Purpose:** Implements Zimop “may-be operation” integer forms.
- **Important symbols/config:** `REQUIRE_ZIMOP`; `trans_mop_r_n` and `trans_mop_rr_n` write zero to `rd`.
- **Dependencies:** Only GPR setter and extension bit.
- **Integration role:** Defines deterministic no-op-like behavior for these encodings in QEMU.
- **Risks:** Very low; trivial behavior.
- **Study notes:** Compare with compressed variant (`trans_rvzcmop.c.inc`) for consistency.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_svinval.c.inc`
- **Purpose:** Implements Svinval instruction translation stubs (invalidation/fence-related supervisor/hypervisor ops).
- **Important symbols/config:** `REQUIRE_SVINVAL`, `REQUIRE_EXT(RVS/RVH)`, helper flush calls (`gen_helper_tlb_flush`, `gen_helper_hyp_*`).
- **Dependencies:** System-mode-only behavior (`#ifndef CONFIG_USER_ONLY`).
- **Integration role:** Currently maps to existing fence/flush behavior with some no-op placeholders.
- **Risks:** Explicitly incomplete semantics (“Do nothing currently” for some instructions), so spec fidelity may be partial.
- **Study notes:** Treat this file as functional baseline, not final semantic implementation.

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_xlrbr.c.inc`
- **Purpose:** Adds vendor/unratified `xlrbr` CRC32/CRC32C translation routines.
- **Important symbols/config:** `REQUIRE_XLRBR`, common `gen_crc`, macro-generated `trans_crc32*`/`trans_crc32c*`, size argument via `tcg_constant_tl`.
- **Dependencies:** Helpers `gen_helper_crc32`/`gen_helper_crc32c`, width gate (`REQUIRE_64BIT` for 64-bit variant).
- **Integration role:** Compact extension hook for custom bitmanip CRC ops.
- **Risks:** Unratified extension semantics may change; compatibility risk for future spec updates.
- **Study notes:** Verify size encoding contract with helper implementation (1/2/4/8-byte modes).

---

### FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_xmips.c.inc`
- **Purpose:** Implements custom MIPS-inspired RISC-V extensions: conditional move (`ccmov`), paired loads/stores (`ldp/lwp/sdp/swp`), and prefetch hint (`pref`).
- **Important symbols/config:** gates `REQUIRE_XMIPSCBOP`, `REQUIRE_XMIPSCMOV`, `REQUIRE_XMIPSLSP`; width constraints for paired doubleword ops.
- **Dependencies:** Standard load/store TCG generation, memop endianness/width, GPR accessors.
- **Integration role:** Vendor extension translation layer adding non-standard data-movement/control idioms.
- **Risks:**
  - Pair ops can write overlapping destination registers if encoding allows it; no explicit guard here.
  - `pref` is implemented as no-op, so performance hint semantics are intentionally ignored.
- **Study notes:** Check encoding spec for required aliasing/alignment constraints; this file mostly emits straightforward memory ops without extra checks.

