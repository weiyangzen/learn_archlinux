# Research: sources/virtualization-containers/qemu/tcg/x86_64/tcg-target-con-set.h

Source group: `group-036797-b11723eaee3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target-con-set.h`
- **Purpose**: Declares x86_64 TCG operand constraint *sets* (output/input shapes) used by op definitions to drive register allocation and immediate acceptance.
- **Important symbols/config**:
  - `C_O*_*`, `C_N*_*` macro invocations encode operand arity and special rules (e.g., `N1` = output must be a new reg).
  - Constraint letters (`r`, `x`, `q`, `L`, `reT`, etc.) map to definitions in `tcg-target-con-str.h`.
- **Dependencies**: Relies on macro machinery from core TCG and per-letter meanings from `tcg-target-con-str.h`.
- **Integration role**: Referenced by `tcg-target.c.inc` op descriptors (`.static_constraint` / dynamic constraints) to select legal operand forms.
- **Risks**:
  - Mismatch between declared set and emitter implementation can cause allocator failures or wrong codegen.
  - Subtle forms like `rO`, `reT`, `xO` are easy to misuse without matching backend semantics.
- **Study notes**: Track each constraint used in `outop_*` definitions and confirm corresponding `out_rrr/out_rri` paths really support that form.

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target-con-str.h`
- **Purpose**: Defines x86-specific constraint letters for register classes and constant classes.
- **Important symbols/config**:
  - Register sets: `REGS('r', ALL_GENERAL_REGS)`, `REGS('x', ALL_VECTOR_REGS)`, `REGS('q', ALL_BYTEL_REGS)`, `REGS('L', ...~SOFTMMU_RESERVE_REGS)`.
  - Constant classes: `CONST('e','I','O','T','W','Z')` mapped to `TCG_CT_CONST_*`.
- **Dependencies**: Depends on masks/constants from `tcg-target.c.inc` (`ALL_*`, `SOFTMMU_RESERVE_REGS`, `TCG_CT_CONST_*`).
- **Integration role**: Shared vocabulary between allocator constraints and constant matcher (`tcg_target_const_match`).
- **Risks**:
  - `L`/`s` exclude softmmu reserved regs; wrong reserve mask handling can break qemu_ld/st fast paths.
  - Byte-register constraints (`q`, `s`) interact with REX/high-byte register hazards.
- **Study notes**: Cross-check each constant letter against optimized branches in `tcg_target_const_match`.

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target-has.h`
- **Purpose**: Declares backend capability flags and extraction/deposit validity rules.
- **Important symbols/config**:
  - CPU feature macros: `have_bmi1`, `have_avx2`, `have_avx512vl`, etc.
  - Backend capability toggles: `TCG_TARGET_HAS_*` for scalar/vector ops and widths.
  - Validation helpers: `tcg_target_sextract_valid`, `tcg_target_extract_valid`, `TCG_TARGET_deposit_valid`.
- **Dependencies**: `cpuinfo` bits from `host/cpuinfo.h`, TCG type/cond enums.
- **Integration role**: Governs op availability, expansion choices, and legal lowering patterns.
- **Risks**:
  - Wrong feature predicate (especially AVX512VL/F coupling) causes illegal instruction emission.
  - Extract/sign-extract validity tightly tied to x86 byte-register encoding quirks.
- **Study notes**: Compare these macros with dynamic checks in `tcg_can_emit_vec_op` and dynamic constraints in `tcg-target.c.inc`.

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target-mo.h`
- **Purpose**: Defines default x86 memory-order model for TCG.
- **Important symbols/config**:
  - `TCG_TARGET_DEFAULT_MO (TCG_MO_ALL & ~TCG_MO_ST_LD)`.
- **Dependencies**: Generic TCG memory-order flags.
- **Integration role**: Baseline ordering assumption used before explicit barriers; aligns with x86 TSO-style behavior.
- **Risks**: If default MO is too weak/strong relative to backend barriers (`tcg_out_mb`), guest memory ordering bugs can appear.
- **Study notes**: Pair with `tcg_out_mb` implementation (`lock orl` for ST_LD barrier).

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target-opc.h.inc`
- **Purpose**: Declares target-specific pseudo-opcodes for vector expansion paths.
- **Important symbols/config**:
  - `DEF(x86_..., outputs, inputs, consts, TCG_OPF_VECTOR)` entries such as `x86_shufps_vec`, `x86_vpshldv_vec`, `x86_vgf2p8affineqb_vec`.
- **Dependencies**: Consumed by TCG opcode tables and `tcg_expand_vec_op`/`tcg_out_vec_op`.
- **Integration role**: Bridge between generic vector transforms and x86-specific instruction forms (UNSPEC-like backend ops).
- **Risks**: Arity/flag mismatch here can desync opcode decoding and emitters.
- **Study notes**: Map each `DEF` entry to its handling case in `tcg_out_vec_op`.

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target.c.inc`
- **Purpose**: Main x86_64 TCG backend implementation: instruction encoding, lowering, feature-gated emission, load/store fast/slow paths, vector expansion, prologue/epilogue, relocation/patching.
- **Important symbols/config**:
  - ABI/regs: `tcg_target_reg_alloc_order`, call arg regs, callee-saves, `_WIN64` branches.
  - Encoding core: `tcg_out_opc`, `tcg_out_vex_opc`, `tcg_out_evex_opc`, ModRM/SIB helpers.
  - Const/constraint glue: `tcg_target_const_match`, many `outop_*` descriptors using `C_*`.
  - Memory ops: `prepare_host_addr`, `tcg_out_qemu_ld_direct`, `tcg_out_qemu_st_direct`, slow-path label patching.
  - Vector path: `tcg_out_vec_op`, `tcg_can_emit_vec_op`, `tcg_expand_vec_op` + expansion helpers.
  - TB flow: branch patching, `goto_tb`, `exit_tb`, prologue/epilogue generation.
- **Dependencies**:
  - Headers in this group (`has.h`, constraint files, `target.h`, memory-order definitions).
  - Core TCG APIs/types (labels, relocs, op indices, temps, helpers, cpuinfo flags).
- **Integration role**: Central backend translating TCG IR ops to host x86 machine code, including runtime feature selection and correctness-critical memory/TB control flow.
- **Risks**:
  - Feature gating drift (BMI/AVX/AVX512/GFNI) can emit unsupported encodings.
  - REX/high-byte register edge cases (`P_REXB_*`, `q` constraints) are correctness-sensitive.
  - SoftMMU fast-path alignment/TLB compare logic is complex; off-by-one/mask issues are high impact.
  - Cross-platform ABI divergence (`_WIN64` XMM save/arg/ret behavior) is easy to regress.
  - 128-bit atomicity and movdqa/movdqu path selection depend on CPU flags + alignment assumptions.
- **Study notes**:
  - Read in layers: (1) encoding primitives, (2) scalar outop descriptors, (3) qemu_ld/st, (4) vector emit/expand.
  - For debugging, trace one IR op from `outop_*` constraint to emitter to final opcode bytes.
  - Verify dynamic constraints (`cset_*`) match actual fallback implementations.

## `sources/virtualization-containers/qemu/tcg/x86_64/tcg-target.h`
- **Purpose**: Target header defining x86_64 TCG register enum and basic target constants.
- **Important symbols/config**:
  - `TCG_TARGET_NB_REGS = 32`, `MAX_CODE_GEN_BUFFER_SIZE`.
  - `TCGReg` enum for GPRs + XMMs, aliases (`RAX=EAX`, etc.).
  - Special registers: `TCG_AREG0 = TCG_REG_EBP`, `TCG_REG_CALL_STACK = TCG_REG_ESP`.
- **Dependencies**: Used throughout backend and generic TCG for register indexing.
- **Integration role**: Canonical register numbering contract for allocator, encoders, call ABI handling.
- **Risks**: Any enum/order mismatch against masks (`ALL_GENERAL_REGS`, `ALL_VECTOR_REGS`) breaks codegen globally.
- **Study notes**: Keep this file mentally synced with reg-name arrays, alloc order, and clobber/reserved sets in `tcg-target.c.inc`.

