# Research: sources/virtualization-containers/qemu/tcg/ppc64/tcg-target-opc.h.inc

Source group: `group-036792-3b305676ab3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target-con-set.h`
- **Purpose:** Declares PowerPC-specific operand constraint-set combinations (`C_Ox_Iy`) used by TCG op definitions.
- **Important symbols/config:** Constraint families like `C_O1_I2(r, r, rC)`, vector forms (`v`), odd-register forms (`o`), and mixed constant/register classes (`rI`, `rZM`, `rZW`, etc.).
- **Dependencies:** Constraint letters are defined in `tcg-target-con-str.h`; macros (`C_O*`) come from TCG core constraint machinery.
- **Integration role:** Referenced by op descriptors in `tcg-target.c.inc` (`.base.static_constraint` / dynamic constraint selectors) to control register allocation and immediate acceptance.
- **Risks:** Any mismatch between declared constraints and emitter assumptions can trigger assertions (`g_assert_not_reached`) or force poor codegen/fallback sequences.
- **Study notes:** Read together with `tcg_target_const_match` in `tcg-target.c.inc` to understand why specific immediate classes exist.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target-con-str.h`
- **Purpose:** Defines PPC constraint letters for register classes and constant classes.
- **Important symbols/config:** `REGS('r'...)`, `REGS('o'...)` (odd GPRs), `REGS('v'...)`; `CONST('C','I','M','N','T','U','W','Z')` mapped to `TCG_CT_CONST_*`.
- **Dependencies:** Uses `ALL_GENERAL_REGS`, `ALL_VECTOR_REGS`, and `TCG_CT_CONST_*` bit definitions from the backend.
- **Integration role:** Parsed by TCG constraint logic; consumed indirectly by all `C_Ox_Iy(...)` sets and constant matching paths.
- **Risks:** Letter semantics are contract-level; changing masks/meanings can silently alter allocation or immediate legality.
- **Study notes:** Keep a quick mapping sheet of letter -> numeric class; it speeds reading op constraints in `tcg-target.c.inc`.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target-has.h`
- **Purpose:** Advertises PPC backend capabilities and ISA-gated features.
- **Important symbols/config:** `have_isa_2_06/2_07/3_00/3_10`, `have_altivec`, `have_vsx`; many `TCG_TARGET_HAS_*` flags; `tcg_target_sextract_valid`.
- **Dependencies:** Runtime `cpuinfo` flags from `host/cpuinfo.h`.
- **Integration role:** Drives op availability, vector feature exposure, and legal lowering choices throughout the backend.
- **Risks:** Incorrect cpu feature detection or gating causes illegal instruction emission or unnecessary fallback paths.
- **Study notes:** Cross-check each `TCG_TARGET_HAS_*` flag against emitters in `tcg-target.c.inc` to see actual implementation coverage.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target-mo.h`
- **Purpose:** Declares target default memory-order model.
- **Important symbols/config:** `TCG_TARGET_DEFAULT_MO 0`.
- **Dependencies:** Generic TCG memory-ordering framework.
- **Integration role:** Baseline for generated memory operations unless stronger ordering is requested explicitly (e.g., via barrier ops).
- **Risks:** Very minimal definition; correctness relies on explicit barrier emission in relevant paths.
- **Study notes:** Pair with `tcg_out_mb` in `tcg-target.c.inc` for actual fence behavior.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target-opc.h.inc`
- **Purpose:** Registers PPC-specific pseudo-opcodes used during vector op expansion.
- **Important symbols/config:** `DEF(ppc_mrgh_vec)`, `ppc_mrgl_vec`, `ppc_msum_vec`, `ppc_muleu_vec`, `ppc_mulou_vec`, `ppc_pkum_vec`.
- **Dependencies:** `DEF(...)` opcode table generation in TCG core; vector expansion logic in backend.
- **Integration role:** `tcg_expand_vec_op` emits these target-specific ops, later lowered by `tcg_out_vec_op`.
- **Risks:** Opcode signature mismatch (arity/flags) would break expansion-lowering contract.
- **Study notes:** Track these names in `tcg_out_vec_op` to see exact hardware instruction sequences.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target.c.inc`
- **Purpose:** Main PPC64 TCG backend: instruction encoding, relocation/patching, ABI call handling, scalar/vector lowering, memory helpers, TB entry/exit, and initialization.
- **Important symbols/config:**
  - ABI and temp regs: `_CALL_*` handling, `TCG_REG_TMP1/TMP2`, `TCG_REG_TB`, vector temps.
  - Constant classes and register masks: `TCG_CT_CONST_*`, `ALL_*_REGS`.
  - Relocation/branch patching: `reloc_pc14/24/34`, `patch_reloc`, `tb_target_set_jmp_target`.
  - Immediate/materialization: `tcg_out_movi_int`, prefixed-instruction alignment and 34-bit forms.
  - Addressing/memory: `tcg_out_mem_long`, `tcg_out_ld/st`, `prepare_host_addr`, `tcg_out_qemu_ld/st`, slow-path helpers.
  - Condition lowering: `tcg_out_cmp`, `tcg_out_setcond`, `tcg_to_bc`, `tcg_to_isel`.
  - Vector pipeline: capability checks (`tcg_can_emit_vec_op`), direct emit (`tcg_out_vec_op`), expansion (`tcg_expand_vec_op`).
  - Backend wiring: many `outop_*` descriptors with constraints; `tcg_target_op_def`; `tcg_target_init`; prologue/epilogue; optional JIT unwind frame.
- **Dependencies:** Heavily coupled to TCG core APIs/types, host `cpuinfo`, PPC ABI conventions, softmmu structures (`CPUTLBEntry`, helper tables), and relocation constants.
- **Integration role:** This file is the executable translation engine for PPC host codegen and the central integration point for opcode selection, register constraints, and runtime patchability.
- **Risks:**
  - High complexity and ISA-conditional paths increase regression risk.
  - ABI-specific call setup (`_CALL_AIX`, ELFv2 r12/TOC rules) is fragile.
  - Prefix alignment and relocation range checks are correctness-critical.
  - SoftMMU fast/slow path logic and alignment/endianness handling are subtle.
  - Constraint/emitter mismatches can fail late via assertions.
- **Study notes:** Best reading order is: register/ABI setup -> const/reloc helpers -> load/store/addressing -> cond/setcond -> op tables (`outop_*`) -> vector expand/emit -> init/prologue.

## `sources/virtualization-containers/qemu/tcg/ppc64/tcg-target.h`
- **Purpose:** PPC target interface header for TCG: register file shape and core target constants.
- **Important symbols/config:** `TCG_TARGET_NB_REGS 64`, instruction unit size `4`, `TCGReg` enum for `R0..R31` and `V0..V31`, aliases (`TCG_REG_CALL_STACK`, `TCG_AREG0`).
- **Dependencies:** Consumed by backend implementation and generic TCG allocator/call logic.
- **Integration role:** Canonical register numbering contract; masks, allocation order, debug names, and constraints rely on this exact ordering.
- **Risks:** Reordering enum values would break masks/encoding assumptions across the backend.
- **Study notes:** Treat enum ordering as ABI-like; verify any reg-mask math against this layout first.

