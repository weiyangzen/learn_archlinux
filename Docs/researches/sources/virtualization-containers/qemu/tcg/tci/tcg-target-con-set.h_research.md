# Research: sources/virtualization-containers/qemu/tcg/tci/tcg-target-con-set.h

Source group: `group-036796-db5caf9e1047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/tci/README`

- **Purpose**: High-level design and usage guide for TCI (Tiny Code Interpreter), a TCG backend that emits bytecode for an interpreter instead of host-native machine code.
- **Important symbols/configuration**:
  - Build flag: `configure --enable-tcg-interpreter`.
  - Debug/compare workflow: `-accel tcg,one-insn-per-tb=on` with `-d ... -D /tmp/qemu.log`.
  - Host-forcing path: `configure --cpu=unknown --enable-tcg-interpreter`.
- **Dependencies**: Refers to `tcg/tci/tcg-target.c.inc`, `tcg/tci/tcg-target.h`, and `tcg/tci.c` (interpreter/disassembler).
- **Integration role**: Defines why/when TCI is used (portability fallback and backend validation against native TCG).
- **Risks**:
  - Explicitly slower than native TCG.
  - Some host/target/endian combinations marked untested or compile-only.
  - Missing opcode implementations can trigger runtime exceptions.
- **Study notes**:
  - The status matrix is key for maturity expectations across 32/64-bit and endianness combinations.
  - The TODO list is effectively a maintenance roadmap (coverage gaps + potential runtime backend selection idea).

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target-con-set.h`

- **Purpose**: Declares TCI operand constraint set templates (`C_O<n>_I<m>(...)`) used by opcode lowering metadata.
- **Important symbols/configuration**:
  - Constraint families like `C_O1_I2(r, r, r)`, `C_O2_I4(...)`, etc.
  - Encodes number of outputs/inputs and allowed operand classes.
- **Dependencies**:
  - Constraint letters are defined in `tcg-target-con-str.h`.
  - Consumed by `tcg-target.c.inc` `outop_*` descriptors.
- **Integration role**: Forms the static/dynamic constraint vocabulary for TCG register allocation and operand validation.
- **Risks**:
  - Limited to `r`-style constraints here; no richer immediate/register class distinctions in this file.
- **Study notes**:
  - Read together with `outop_*` declarations in `tcg-target.c.inc` to map operation support surface.

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target-con-str.h`

- **Purpose**: Defines target-specific operand constraint letters for TCI.
- **Important symbols/configuration**:
  - `REGS('r', MAKE_64BIT_MASK(0, TCG_TARGET_NB_REGS))`: `r` means any TCI register.
- **Dependencies**:
  - Uses `TCG_TARGET_NB_REGS` from `tcg-target.h`.
  - Used by `tcg-target-con-set.h` and constraint checking paths.
- **Integration role**: Single source for register-class definition used by allocator/constraint matching.
- **Risks**:
  - One broad register class may reduce ability to encode nuanced allocation restrictions.
- **Study notes**:
  - TCI’s simplified VM model shows up here as intentionally broad register eligibility.

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target-has.h`

- **Purpose**: Compile-time feature capability table for this TCG target.
- **Important symbols/configuration**:
  - Disabled: `TCG_TARGET_HAS_extr_i64_i32`, `TCG_TARGET_HAS_qemu_ldst_i128`.
  - Enabled: `TCG_TARGET_HAS_tst`.
  - Validity hooks always true: `TCG_TARGET_extract_valid`, `...sextract_valid`, `...deposit_valid`.
- **Dependencies**: Queried by generic TCG codegen paths to decide legal lowering options.
- **Integration role**: Guards feature use and influences fallback/expansion strategies in shared TCG logic.
- **Risks**:
  - Capability misdeclaration can cause invalid codegen paths or missed optimizations.
- **Study notes**:
  - “valid always true” pushes correctness burden to opcode emission/interpreter semantics.

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target-mo.h`

- **Purpose**: Defines default memory-ordering model for TCI backend.
- **Important symbols/configuration**:
  - `#define TCG_TARGET_DEFAULT_MO 0`.
- **Dependencies**: Consumed by TCG memory barrier/order logic.
- **Integration role**: Chooses consistency-over-performance baseline across hosts for interpreter backend.
- **Risks**:
  - Conservative model may add overhead; comment explicitly accepts this tradeoff.
- **Study notes**:
  - File documents policy: avoid host-specific MO tuning in TCI; use native backend for performance.

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target-opc.h.inc`

- **Purpose**: Declares TCI-private opcodes bridging generator and interpreter.
- **Important symbols/configuration**:
  - VM-specific ops: `tci_movi`, `tci_movl`, `tci_setcarry`.
  - 32-bit specializations: `tci_clz32/ctz32/div*/rem*/rot*/setcond32/movcond32`.
  - Extended qemu access forms: `tci_qemu_ld_rrr`, `tci_qemu_st_rrr`.
  - All tagged `TCG_OPF_NOT_PRESENT` (not normal frontend-visible generic ops).
- **Dependencies**:
  - Used in `tcg-target.c.inc` via `INDEX_op_tci_*`.
  - Must be implemented/decoded by interpreter side (`tcg/tci.c` per README).
- **Integration role**: Compatibility shim where generic opcode encoding is insufficient (immediate size/type-specific semantics).
- **Risks**:
  - Generator/interpreter drift on opcode numbering/semantics is a high-impact failure mode.
- **Study notes**:
  - Track all `INDEX_op_tci_*` callsites to understand why each pseudo-op exists.

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target.c.inc`

- **Purpose**: Core TCI backend code generator: emits 32-bit bytecode words, defines lowering handlers (`outop_*`), calling convention details, relocation/patching, register setup.
- **Important symbols/configuration**:
  - Call ABI constants: `TCG_TARGET_CALL_STACK_OFFSET`, `TCG_TARGET_STACK_ALIGN`, arg/ret kinds.
  - Register allocation order: `tcg_target_reg_alloc_order` prioritizes `R4..R15`, then call-clobbered-ish lower regs.
  - Bytecode encoders: `tcg_out_op_*` family (`_ri`, `_rrr`, `_rrrc`, etc.).
  - Relocation: `patch_reloc(... type == 20)` with 20-bit signed diff.
  - Immediate handling: `tcg_out_movi` chooses `tci_movi` (20-bit immediate) vs pool-label `tci_movl`.
  - Opcode lowering tables: many `outop_*` implemented; several explicitly `C_NotImplemented`.
  - QEMU memory ops: `tgen_qemu_ld/st` switches to `tci_qemu_*_rrr` when `MemOpIdx` exceeds 16-bit payload.
  - Target init: register availability, clobber mask, reserved regs (`TMP`, `CALL_STACK`), frame layout.
- **Dependencies**:
  - Uses TCG core types/helpers (`TCGContext`, `TCGOpcode`, `TCGOutOp*`, `deposit32`, `sextract32`, `new_pool_label`, `tcg_out_reloc`, etc.).
  - Uses constraints from `tcg-target-con-set.h` (`C_O1_I2`, `C_Dynamic`, `C_NotImplemented`).
  - Depends on interpreter implementation for runtime semantics of emitted ops.
- **Integration role**:
  - Central bridge from target-independent TCG IR ops to TCI VM bytecode stream.
  - Encodes architectural assumptions (16 regs, 32-bit instruction units, stack-based call args).
- **Risks**:
  - `tcg_target_op_def` returns `C_NotImplemented` universally in snippet; correctness depends on newer `outop_*` infrastructure paths using static/dynamic descriptors.
  - Several operations/paths hard-fail (`g_assert_not_reached`) or return unsupported (`false`), e.g. slow paths, `xchg`, `sti`, `addi_ptr`.
  - 20-bit branch/call-relocation ranges can overflow TB and trigger `tcg_raise_tb_overflow`.
  - `tgen_movcond` ignores const-operand flags and treats operands as registers in emission.
- **Study notes**:
  - Best reading strategy: follow opcode families (`arith`, `bit`, `load/store`, `control`) and map each to matching interpreter decode.
  - Pay attention to type-dependent opcode selection (`I32` special ops vs generic ops).

---

## `sources/virtualization-containers/qemu/tcg/tci/tcg-target.h`

- **Purpose**: Declares TCI target identity and register model.
- **Important symbols/configuration**:
  - `TCG_TARGET_INTERPRETER 1`.
  - `TCG_TARGET_INSN_UNIT_SIZE 4`, `MAX_CODE_GEN_BUFFER_SIZE ((size_t)-1)`.
  - `TCG_TARGET_NB_REGS 16`.
  - Register enum `TCG_REG_R0..R15`; aliases: `TCG_REG_TMP=R13`, `TCG_AREG0=R14`, `TCG_REG_CALL_STACK=R15`.
  - `HAVE_TCG_QEMU_TB_EXEC`.
- **Dependencies**:
  - Used by constraint definitions, allocator setup, encoder assumptions in `tcg-target.c.inc`.
- **Integration role**: Defines VM “hardware contract” for TCI generator/interpreter pair.
- **Risks**:
  - Register alias assumptions are pervasive; changing them requires coordinated updates across emission and interpreter execution model.
- **Study notes**:
  - This file plus `tcg-target.c.inc` gives the complete virtual-ISA register/call-frame worldview for TCI.

