# Research: sources/virtualization-containers/qemu/tcg/s390x/tcg-target-con-set.h

Source group: `group-036794-f7ff65cc171e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target-con-set.h`
- **Purpose:** Declares S390x TCG operand-constraint *combinations* (`C_O*_I*`) used by op definitions to enforce legal register/immediate forms and aliasing rules.
- **Important symbols/configuration:** Macros like `C_O1_I2(r, r, rC)`, `C_O2_I3(o, m, 0, 1, r)`, `C_O1_I4(v, v, v, vZM, v)` encode output/input counts, allowed classes, and fixed-operand ties (`0`, `1`).
- **Dependencies:** Consumes constraint letters from `tcg-target-con-str.h`; relies on generic TCG macro machinery that expands these declarations into constraint-set IDs.
- **Integration role:** Central contract between per-op emitters in `tcg-target.c.inc` and TCG register allocator/constant matcher.
- **Risks:** Wrong set selection can silently force bad codegen choices (extra moves, impossible allocations, or wrong tied-operand assumptions).
- **Study notes:** Track where each set is referenced via `.static_constraint`/`.dynamic_constraint` in outop tables.

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target-con-str.h`
- **Purpose:** Defines atomic constraint letters for S390x registers and immediates.
- **Important symbols/configuration:** `REGS('r', ALL_GENERAL_REGS)`, `REGS('v', ALL_VECTOR_REGS)`, `REGS('o', 0xaaaa)`; immediate classes `C/I/J/K/M/N/R/U/V/Z` mapped to `TCG_CT_CONST_*`.
- **Dependencies:** Bit definitions come from `tcg-target.c.inc` (`TCG_CT_CONST_*`, register masks).
- **Integration role:** Feeds both static constraint parsing and runtime constant matching (`tcg_target_const_match`).
- **Risks:** Register-mask mismatch or constant-class drift breaks allocator assumptions and immediate fast paths.
- **Study notes:** Keep this in sync with `tcg_target_const_match` semantics, especially compound classes like invert/RISBG-related forms.

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target-has.h`
- **Purpose:** Declares target capability flags and feature gating for op availability.
- **Important symbols/configuration:** Facility constants (`FACILITY_*`), `s390_facilities[3]`, `HAVE_FACILITY(X)`, `TCG_TARGET_HAS_*` booleans, and `tcg_target_sextract_valid`.
- **Dependencies:** Runtime facility probing in `tcg-target.c.inc` (`query_s390_facilities`) populates `s390_facilities`.
- **Integration role:** Governs whether scalar/vector ops and conditional forms are emitted or dynamically disabled.
- **Risks:** Incorrect facility bits can lead to illegal instructions at runtime; over-advertised vector support is explicitly mitigated by checking `HWCAP_S390_VXRS`.
- **Study notes:** Distinguish “required at startup” vs “optional runtime” facilities; many dynamic constraint callbacks depend on these flags.

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target-mo.h`
- **Purpose:** Sets the default target memory-ordering model for s390x TCG.
- **Important symbols/configuration:** `TCG_TARGET_DEFAULT_MO (TCG_MO_ALL & ~TCG_MO_ST_LD)`.
- **Dependencies:** Generic TCG memory-model constants.
- **Integration role:** Baseline ordering behavior used by generated memory ops and barriers.
- **Risks:** Wrong default could over-serialize (perf hit) or under-serialize (memory ordering bugs).
- **Study notes:** Correlate with `tcg_out_mb` behavior (`BCR` serialization for `TCG_MO_ST_LD`).

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target-opc.h.inc`
- **Purpose:** Adds s390x-specific pseudo-opcodes for vector expansion.
- **Important symbols/configuration:** `DEF(s390_vuph_vec)`, `DEF(s390_vupl_vec)`, `DEF(s390_vpks_vec)` with `TCG_OPF_VECTOR`.
- **Dependencies:** Used by `tcg_expand_vec_op`/`tcg_out_vec_op` in backend.
- **Integration role:** Enables target-specific lowering of saturating vector ops via unpack/pack sequences.
- **Risks:** Opcode/arity mismatch would break op decoding or vector expansion paths.
- **Study notes:** These behave like backend UNSPEC ops; search for `INDEX_op_s390_*` usage to follow expansion pipeline.

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target.c.inc`
- **Purpose:** Core s390x TCG backend: instruction encoding, constraint-aware op lowering, softmmu/user-mode memory access emission, branching/calls, vector ops, and target init/prologue/epilogue.
- **Important symbols/configuration:**  
  - ABI/config: `TCG_TARGET_STACK_ALIGN`, call arg/ret policies, `TCG_TMP0`, `TCG_VEC_TMP0`, `TCG_GUEST_BASE_REG`.  
  - ISA model: `S390Opcode` enum for scalar/vector encodings.  
  - Feature state: global `s390_facilities[3]`, `HAVE_FACILITY` use, `query_s390_facilities()`.  
  - Constant/legality logic: `tcg_target_const_match`, `risbg_mask`, `is_const_p16/p32`.  
  - Emission helpers: `tcg_out_insn_*` format writers, `tcg_out_mem`, `tcg_out_vrx_mem`, branch/call helpers.  
  - Op bindings: many `outop_*` tables with static/dynamic constraints and emit callbacks.  
  - MMU paths: `prepare_host_addr`, direct `qemu_ld/st`, slow-path label patching, i128 load/store handling.  
  - Vector backend: `tcg_out_vec_op`, `tcg_can_emit_vec_op`, `tcg_expand_vec_op`.
- **Dependencies:** Broadly tied to generic TCG internals (op indices, temp/label handling, relocation APIs, helper-call conventions, MemOp/softmmu structures) and s390 facility/hwcap environment.
- **Integration role:** This is the executable backend implementation behind all s390x TCG host code generation.
- **Risks:**  
  - Facility gating mistakes can emit unsupported instructions.  
  - Constraint mismatches can violate register pairing rules (`div/mul2`, i128 paths) or tied operands.  
  - Relocation/immediate-range logic (`patch_reloc`, branch displacement, constant pools) is correctness-critical.  
  - Softmmu fast-path address checks/alignment logic is subtle and high impact.
- **Study notes:**  
  - Start from `tcg_target_init`, `tcg_target_op_def`, and `outop_*` tables to map IR op -> emitter.  
  - Then trace shared helpers (`tcg_out_movi`, compare/setcond, memory helpers).  
  - Vector support has two layers: direct emit (`tcg_out_vec_op`) and expansion fallback (`tcg_expand_vec_op`).

## `sources/virtualization-containers/qemu/tcg/s390x/tcg-target.h`
- **Purpose:** Declares s390x backend target constants and register numbering visible to generic TCG.
- **Important symbols/configuration:** `TCG_TARGET_INSN_UNIT_SIZE = 2`, `MAX_CODE_GEN_BUFFER_SIZE`, `enum TCGReg` (GPRs `R0..R15`, vectors `V0..V31`), aliases `TCG_AREG0=R10`, `TCG_REG_CALL_STACK=R15`, `TCG_TARGET_NB_REGS=64`.
- **Dependencies:** Consumed by backend implementation and generic allocator/codegen interfaces.
- **Integration role:** Canonical register namespace and architectural limits for this target.
- **Risks:** Any enum/index drift would corrupt encoding and allocator behavior.
- **Study notes:** Keep this synchronized with debug reg names, allocation order, and register-mask constants in `tcg-target.c.inc`.

