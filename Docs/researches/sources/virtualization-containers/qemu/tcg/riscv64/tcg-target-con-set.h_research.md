# Research: sources/virtualization-containers/qemu/tcg/riscv64/tcg-target-con-set.h

Source group: `group-036793-25eb26e6f76f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target-con-set.h`
- **Purpose:** Declares reusable TCG operand constraint-set signatures (`C_Ox_Iy(...)`) for RISC-V backend op lowering/selection.
- **Important symbols/config:** Constraint sets cover scalar (`r`, `rz`, `ri`, `rI`, `rM`) and vector (`v`, `vK`, `vL`) operand patterns, including mixed scalar/vector forms.
- **Dependencies:** Uses constraint letters defined in `tcg-target-con-str.h`; consumed by op descriptors in backend (`.static_constraint` / dynamic choices).
- **Integration role:** Central “vocabulary” for matching legal operand forms during TCG instruction selection and register allocation.
- **Risks:** Mis-specified set (wrong immediates/register class/order) can silently force suboptimal codegen paths or trigger impossible matches.
- **Study notes:** Map each macro arity to concrete ops in `tcg-target.c.inc` (e.g., `C_O1_I2(r, r, rI)` for ALU reg/imm dual forms, vector compare/select sets for RVV).

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target-con-str.h`
- **Purpose:** Defines target-specific constraint letters for register classes and immediate classes.
- **Important symbols/config:**  
  - `REGS('r', ALL_GENERAL_REGS)`, `REGS('v', ALL_VECTOR_REGS)`  
  - `CONST('I', TCG_CT_CONST_S12)`, `CONST('K', TCG_CT_CONST_S5)`, `CONST('L', TCG_CT_CONST_CMP_VI)`, `CONST('M', TCG_CT_CONST_M12)`
- **Dependencies:** Bit flags (`TCG_CT_CONST_*`) and register masks (`ALL_*`) are defined in `tcg-target.c.inc`.
- **Integration role:** Bridges textual constraint letters in op definitions to concrete masks/ranges for matcher and allocator.
- **Risks:** Immediate class boundaries must align with encoder semantics; mismatch causes wrong acceptance/rejection of immediate forms.
- **Study notes:** `K` and `L` are RVV-specific immediate classes and directly connect to vector compare/immediate emission logic.

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target-has.h`
- **Purpose:** Advertises backend feature support and target-validity predicates for extract/sextract/deposit and vector capabilities.
- **Important symbols/config:**  
  - Capability macros: `TCG_TARGET_HAS_*` (scalar + vector)  
  - Runtime-gated vector width support via `cpuinfo & CPUINFO_ZVE64X`  
  - `tcg_target_extract_valid`, `tcg_target_sextract_valid`, `TCG_TARGET_deposit_valid(...) 0`
- **Dependencies:** `host/cpuinfo.h` feature bits (`ZBA`, `ZBB`, `ZBS`, `ZVE64X`), TCG type enums.
- **Integration role:** Guides middle-end expansion and opcode choice; determines when backend-native lowering is legal.
- **Risks:** Incorrect gating against CPU extensions can emit unsupported instructions; conservative false negatives reduce performance.
- **Study notes:** Special-cases for `ofs+len==32` on I64 are key for `SRLIW`/`add.uw`-based extract patterns.

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target-mo.h`
- **Purpose:** Defines default memory ordering model for this backend.
- **Important symbols/config:** `#define TCG_TARGET_DEFAULT_MO 0`.
- **Dependencies:** Used by generic TCG memory-ordering machinery.
- **Integration role:** Baseline MO behavior; explicit barriers are emitted via backend logic (`tcg_out_mb` in `tcg-target.c.inc`).
- **Risks:** Minimal here; correctness depends more on barrier emission for atomic/ordered ops elsewhere.
- **Study notes:** Keep in sync with host memory model assumptions and TCG’s MO flag interpretation.

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target-opc.h.inc`
- **Purpose:** Reserved include point for target-specific host-vector expansion opcodes (“UNSPEC-like” internal op IDs).
- **Important symbols/config:** In this snippet, no opcode definitions are present (header/comment only).
- **Dependencies:** Intended to be referenced by `tcg_expand_vec_op` pipelines when custom pseudo-opcodes exist.
- **Integration role:** Currently effectively a placeholder in this backend state.
- **Risks:** If future vector expansion expects symbols here but file remains empty, build/runtime integration will fail.
- **Study notes:** Cross-check with other targets that populate this file to understand expected pattern.

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target.c.inc`
- **Purpose:** Core RISC-V64 TCG backend implementation: instruction encoding/emission, relocations, op lowering, memory/TLB fast paths, call/prologue/epilogue, vector support, and backend init.
- **Important symbols/config:**  
  - ABI/call setup: `TCG_TARGET_STACK_ALIGN`, arg regs `A0..A7`, callee-save list.  
  - Register masks/classes: `ALL_GENERAL_REGS`, `ALL_VECTOR_REGS`, grouped vector masks.  
  - Immediate classes: `TCG_CT_CONST_S12/M12/S5/CMP_VI`.  
  - Full opcode enum `RISCVInsn` including base ISA + `Zba/Zbb/Zicond` + RVV 1.0 opcodes.  
  - Constraint matching: `tcg_target_const_match`.  
  - Encoders (`encode_r/i/s/sb/u/uj`, vector encoders) and emission wrappers (`tcg_out_*`).  
  - Relocation patchers: branch/jal/call.  
  - Scalar/vector op tables (`outop_*`), dynamic constraints gated by `cpuinfo`.  
  - SoftMMU/user-mode address prep and qemu ld/st slow-path label mechanics.  
  - Vector vtype caching/probing (`riscv_vset_cache`, `probe_frac_lmul`).
- **Dependencies:** Tight coupling with TCG core APIs/types, `cpuinfo` extension bits, QEMU memory/TLB structs, relocation constants, helper-call infrastructure.
- **Integration role:** This is the backend’s execution engine translating generic TCG ops into host RISC-V machine code and handling runtime patching/dispatch.
- **Risks:**  
  - Feature-gated paths (`ZBB/ZBA/ZICOND/ZVE64X`) must remain perfectly consistent with capability macros.  
  - Relocation/immediate range logic is correctness-critical for control flow and constant materialization.  
  - Vector state (`vtype`) caching/probing mistakes can cause wrong RVV semantics.  
  - Several ops are intentionally `C_NotImplemented`; unexpected upstream use could surface gaps.
- **Study notes:**  
  - Trace flow: `tcg_target_op_def`/`outop_*` -> `tcg_out_*` emitters -> `encode_*`.  
  - Pay special attention to `prepare_host_addr` (fast/slow path split) and `tcg_out_movi` (multiple constant strategies).  
  - RVV compare/select path (`tcg_out_cmpsel`) is a compact example of constraints + opcode mapping + mask semantics.

## `sources/virtualization-containers/qemu/tcg/riscv64/tcg-target.h`
- **Purpose:** Declares target-wide constants and register enum for RISC-V TCG backend.
- **Important symbols/config:**  
  - `TCG_TARGET_INSN_UNIT_SIZE 4`, `TCG_TARGET_NB_REGS 64`.  
  - `TCGReg` enum covering 32 GPR + 32 RVV registers.  
  - Aliases: `TCG_AREG0=S0`, `TCG_GUEST_BASE_REG=S1`, temps `TMP0/1/2 = T6/T5/T4`.
- **Dependencies:** Consumed throughout backend and TCG core for register allocation, calling convention, and helper interfaces.
- **Integration role:** Foundational ABI/register contract used by all RISC-V target code.
- **Risks:** Alias/register role changes have broad blast radius (prologue/epilogue, reserved regs, temp clobber assumptions).
- **Study notes:** Match this enum ordering with debug names/allocation order in `tcg-target.c.inc` to avoid register-index misunderstandings.

