# Research: sources/virtualization-containers/qemu/tcg/sparc64/tcg-target-con-str.h

Source group: `group-036795-a81fa5488204`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target-con-set.h`
- **Purpose:** Declares SPARC64 TCG operand constraint-set combinations (`C_Ox_Iy`) used by opcode emitters.
- **Important symbols/config:** Uses constraint letters `r`, `z`, `I`, `J` via combos like `C_O1_I2(r, r, rJ)` and `C_O1_I4(r, r, rJ, rI, 0)`.
- **Dependencies:** Relies on constraint letters from `tcg-target-con-str.h` and core TCG `C_O*_*` macros.
- **Integration role:** Referenced by `outop_*` descriptors in `tcg-target.c.inc` to select register/immediate forms.
- **Risks:** If these sets drift from actual instruction immediate widths (11/13 bits), TCG may choose invalid encodings or force extra moves.
- **Study notes:** Cross-check each `outop_*`’s `.static_constraint`/`.dynamic_constraint` against emitter paths (`rrr` vs `rri`).

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target-con-str.h`
- **Purpose:** Defines target-specific constraint letters for SPARC64 registers and constants.
- **Important symbols/config:** `REGS('r', ALL_GENERAL_REGS)`, `CONST('I', TCG_CT_CONST_S11)`, `CONST('J', TCG_CT_CONST_S13)`.
- **Dependencies:** `ALL_GENERAL_REGS`, `TCG_CT_CONST_S11`, `TCG_CT_CONST_S13` are defined in `tcg-target.c.inc`.
- **Integration role:** Feeds TCG matcher so immediate operands can use short encodings when legal.
- **Risks:** Constant-class definitions must stay consistent with `tcg_target_const_match`; mismatch causes wrong form selection.
- **Study notes:** Track `I`/`J` through `tcg_target_const_match` and `INSN_IMM11`/`INSN_IMM13`.

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target-has.h`
- **Purpose:** Advertises which generic TCG ops/features SPARC64 backend supports.
- **Important symbols/config:** `TCG_TARGET_HAS_tst=1`; `extr_i64_i32=0`; `qemu_ldst_i128=0`; `extract_valid` only for `I64` when `ofs+len==32`; `deposit_valid=0`.
- **Dependencies:** Consumed by TCG frontend/legalization logic.
- **Integration role:** Controls when TCG emits native ops vs decomposes into helper/alternate sequences.
- **Risks:** Conservative `*_HAS_*` flags reduce optimization; incorrect `*_valid` predicates can miscompile bitfield ops.
- **Study notes:** Compare with implemented emitters (`tgen_extract`, `tgen_sextract`, missing `deposit`).

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target-mo.h`
- **Purpose:** Defines target default memory-order model for generated code.
- **Important symbols/config:** `TCG_TARGET_DEFAULT_MO 0`.
- **Dependencies:** Combined with TCG memory-order flags and explicit `tcg_out_mb`.
- **Integration role:** Sets baseline ordering assumptions; barriers are emitted explicitly where needed.
- **Risks:** If callers assume stronger default ordering, weak defaults can expose race/order bugs.
- **Study notes:** Check how often `tcg_out_mb` is used relative to guest memory model requirements.

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target-opc.h.inc`
- **Purpose:** Placeholder for target-specific opcode enum extensions.
- **Important symbols/config:** None (`/* No target specific opcodes. */`).
- **Dependencies:** TCG opcode framework.
- **Integration role:** Confirms backend relies only on standard TCG op set.
- **Risks:** None direct; any new SPARC-specific pseudo-op would require touching this file.
- **Study notes:** Keep in mind when adding backend-only op fast paths.

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target.c.inc`
- **Purpose:** Main SPARC64 host backend emitter for QEMU TCG: instruction encoding, register policy, prologue/epilogue, branching, ALU, loads/stores, and helper slow paths.
- **Important symbols/config:**
  - ABI/stack: `TCG_TARGET_STACK_BIAS`, `TCG_TARGET_CALL_STACK_OFFSET`, call arg regs `%o0-%o5`.
  - Register policy: allocation order, reserved regs (`g0/g6/g7/i6/i7/o6`, temp regs `T1/T2/T3`), `TCG_REG_TB=i1`.
  - Encoding macros: `INSN_OP*`, `INSN_IMM*`, SPARC op constants (`ARITH_*`, `SHIFT_*`, load/store, `MEMBAR`, branches).
  - Const/reloc machinery: `check_fit_*`, `patch_reloc`, `tcg_out_movi_int` (immediate synthesis + constant pool).
  - Feature probes: `use_popc_instructions`, `use_vis3_instructions` via `AT_HWCAP`.
  - SoftMMU fast/slow path glue: `prepare_host_addr`, `tcg_out_qemu_{ld,st}_slow_path`, `qemu_{ld,st}_helpers`.
- **Dependencies:**
  - Core TCG/QEMU infra (`TCGContext`, labels/relocs, `tcg_out32`, helper-call plumbing, TB linking, memop utilities).
  - Host ABI and auxv hwcaps (`qemu_getauxval`, `HWCAP_SPARC_*`).
  - SoftMMU structs/offset helpers (`CPUTLBDescFast`, `CPUTLBEntry`, `tlb_mask_table_ofs`).
- **Integration role:** This is the executable codegen backend for SPARC64 hosts; `outop_*` tables map generic TCG ops to emitter routines and constraints.
- **Risks:**
  - Many ops are explicitly `C_NotImplemented` (e.g., `deposit`, bswap, rotate, rem, clz/ctz, i128 paths), forcing fallback expansion/helper paths.
  - Several functions intentionally `g_assert_not_reached()` (`ext8s`, `ext16s`, `addi_ptr`), so incorrect legalization assumptions can crash debug builds.
  - `tb_target_set_jmp_target` is empty here; direct TB patching behavior depends on external flow and may limit optimization.
  - Immediate-width-sensitive paths (`S11/S13`, `IMM10/11/13`) are correctness-critical; constraint mismatch can break codegen.
- **Study notes:**
  - Start from `tcg_target_init` and `outop_*` descriptors to understand capability surface.
  - Trace one op family end-to-end (constraint set -> `tgen_*` -> `tcg_out_*` -> encoded insn).
  - For memory paths, separately trace `CONFIG_SOFTMMU` and non-SoftMMU branches in `prepare_host_addr`.
  - Review delay-slot handling (`tcg_out_mov_delay`, explicit `nop`) when auditing control-flow emitters.

## `sources/virtualization-containers/qemu/tcg/sparc64/tcg-target.h`
- **Purpose:** Declares SPARC64 TCG target constants and register enumeration.
- **Important symbols/config:** `TCG_TARGET_INSN_UNIT_SIZE=4`, `TCG_TARGET_NB_REGS=32`, `MAX_CODE_GEN_BUFFER_SIZE=2*GiB`, `TCGReg` enum (`G*`, `O*`, `L*`, `I*`), `TCG_AREG0=I0`, `TCG_REG_ZERO=G0`.
- **Dependencies:** Used by backend implementation and generic TCG register-set logic.
- **Integration role:** Canonical target contract header shared across SPARC64 TCG backend components.
- **Risks:** Any enum/order change would be high-impact and must match encoding macros and debug register-name tables.
- **Study notes:** Keep this file synchronized mentally with `tcg_target_reg_names`, allocation order, and call-clobber setup in `tcg-target.c.inc`.

