# Research: sources/virtualization-containers/qemu/tcg/aarch64/tcg-target-opc.h.inc

Source group: `group-036790-6f08bd3b7d2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target-con-set.h`
- **Purpose**: Declares AArch64 TCG operand constraint-set combinations (`C_O*_I*`) used by op emitters for register allocation and constant matching.
- **Important symbols/config**: `C_O0_I1`, `C_O1_I2`, `C_O2_I1`, etc.; letters (`r`, `w`, `rz`, `rC`, `rA`, `rL`, `rMZ`, `wN`, `wO`, `wZ`) map to register/constant classes defined elsewhere.
- **Dependencies**: Relies on macros generated/consumed by TCG core and letter definitions in `tcg-target-con-str.h`.
- **Integration role**: Forms the ABI between target backend instruction selectors and generic TCG register allocator.
- **Risks**: Wrong constraints can cause illegal instruction forms, excessive moves, or allocator failures; mixed scalar/vector constraints are especially sensitive.
- **Study notes**: Read together with `outop_*` definitions in `tcg-target.c.inc` to see concrete usage patterns.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target-con-str.h`
- **Purpose**: Defines AArch64 constraint letters for register classes and immediate classes.
- **Important symbols/config**:  
  `REGS('r', ALL_GENERAL_REGS)`, `REGS('w', ALL_VECTOR_REGS)`;  
  `CONST('A'/'C'/'L'/'M'/'O'/'N'/'Z', TCG_CT_CONST_*)`.
- **Dependencies**: Uses bitmasks (`ALL_GENERAL_REGS`, `ALL_VECTOR_REGS`) and constant-class flags defined in `tcg-target.c.inc`.
- **Integration role**: Canonical mapping from short constraint letters to backend-specific legality tests (`tcg_target_const_match`).
- **Risks**: Any mismatch between letter intent and match logic causes silent codegen quality/correctness issues.
- **Study notes**: Cross-check each CONST class against `is_aimm/is_limm/...` helpers.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target-has.h`
- **Purpose**: Advertises backend feature support and capability toggles to generic TCG.
- **Important symbols/config**: `have_lse`, `have_lse2`; `TCG_TARGET_HAS_qemu_ldst_i128` varies by `CONFIG_USER_ONLY`; many `TCG_TARGET_HAS_*_vec` toggles; extract/deposit validity macros always `1`.
- **Dependencies**: Host CPU feature bits from `host/cpuinfo.h`; build mode via `CONFIG_USER_ONLY`.
- **Integration role**: Governs opcode expansion paths and whether helpers/fallbacks are required.
- **Risks**: Incorrect feature reporting can trigger unsupported instruction emission or miss faster paths.
- **Study notes**: Pay attention to the i128 load/store comment: FEAT_LSE2 impacts atomic strategy and helper usage.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target-mo.h`
- **Purpose**: Sets target default memory-order model knobs.
- **Important symbols/config**: `TCG_TARGET_DEFAULT_MO 0`.
- **Dependencies**: Consumed by generic TCG memory-order handling.
- **Integration role**: Baseline ordering policy for generated memory ops before explicit barriers.
- **Risks**: Subtle consistency bugs if default is changed without auditing barrier emission paths.
- **Study notes**: Pair with `tcg_out_mb` implementation in `tcg-target.c.inc`.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target-opc.h.inc`
- **Purpose**: Declares backend-private pseudo-opcodes used during vector-op expansion.
- **Important symbols/config**: `DEF(aa64_sshl_vec, ...)`, `DEF(aa64_sli_vec, ...)`, both flagged `TCG_OPF_VECTOR`.
- **Dependencies**: Consumed by `tcg_expand_vec_op`/`tcg_out_vec_op` in the backend.
- **Integration role**: Bridge opcodes for target-specific lowering of generic vector rotates/shifts.
- **Risks**: Arity/flags mismatch would break IR-to-emitter contracts.
- **Study notes**: Track where `INDEX_op_aa64_*` is generated and then emitted.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target.c.inc`
- **Purpose**: Main AArch64 TCG backend implementation: register policy, relocation/patching, instruction encoding helpers, scalar/vector op lowering, softmmu fast/slow paths, TB prologue/epilogue, and JIT metadata.
- **Important symbols/config**:
  - Register/call setup: `tcg_target_reg_alloc_order`, arg regs `x0..x7`, temps `x16/x17/x30`, vector temp `v31`, guest base `x28`.
  - Relocations: `reloc_pc26/19/14`, `patch_reloc`, `tb_target_set_jmp_target`.
  - Immediate legality/matching: `is_aimm`, `is_limm`, SIMD immediate helpers, `tcg_target_const_match`.
  - Instruction enum/emitters: `AArch64Insn`, many `tcg_out_insn_*` format-specific writers.
  - Load/store/addressing: scaled/unscaled/reg-offset selection in `tcg_out_ldst`.
  - SoftMMU integration: `prepare_host_addr`, fast-path TLB compare, `tcg_out_qemu_ld/st_*`, slow-path helper calls.
  - 128-bit accesses: `tcg_out_qemu_ldst_i128` with LSE2-sensitive pair vs `LDXP/STXP` loop logic.
  - Op mappings: many `outop_*` structures binding TCG ops to emitters + constraints.
  - Vector backend: `tcg_out_vec_op`, `tcg_can_emit_vec_op`, `tcg_expand_vec_op`.
  - Backend init/prologue: `tcg_target_init`, `tcg_target_qemu_prologue`, `tcg_out_tb_start`, debug frame registration.
- **Dependencies**: Core TCG APIs/types/macros, host feature bits (`cpuinfo`), softmmu structures (`CPUTLBEntry`, `CPUTLBDescFast`), helper tables (`qemu_ld_helpers`, `qemu_st_helpers`), pool/reloc/label machinery.
- **Integration role**: Central target backend translating TCG IR into executable AArch64 code and runtime patchable TB control flow.
- **Risks**:
  - Relocation bitfield mistakes can cause control-flow corruption.
  - Constraint/immediate-class mismatches can emit invalid encodings.
  - i128 atomic path is architecture-feature and alignment sensitive.
  - SoftMMU fast-path compare/address composition is correctness-critical.
  - BTI emission depends on runtime feature checks; branch target typing assumptions matter.
- **Study notes**:
  - Follow one op end-to-end: `outop_*` constraint -> `tgen_*` -> `tcg_out_insn_*`.
  - Compare scalar vs vector lowering and where generic ops are expanded.
  - Audit memory paths separately for `tcg_use_softmmu` true/false.
  - Keep `XZR` vs `SP` encoding caveats in mind when reading address-gen code.

### `sources/virtualization-containers/qemu/tcg/aarch64/tcg-target.h`
- **Purpose**: Declares AArch64 TCG target ABI: instruction size, register enum, aliases, register count.
- **Important symbols/config**: `TCG_TARGET_INSN_UNIT_SIZE=4`; `TCGReg` enum for `X0..X30`, `SP/XZR=31`, `V0..V31`; aliases `FP`, `LR`, `AREG0`; `TCG_TARGET_NB_REGS=64`.
- **Dependencies**: Included by backend/core TCG code requiring target register identities.
- **Integration role**: Foundational register numbering contract used across constraints, emitters, and allocator masks.
- **Risks**: Enum/order changes would break bitmask assumptions (`ALL_GENERAL_REGS`, `ALL_VECTOR_REGS`) and encoding helpers.
- **Study notes**: Validate all register-mask constants and reserved/clobber sets against this numbering.

