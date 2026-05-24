# Research: sources/gaming/wine/libs/capstone/arch/ARM/ARMGenRegisterName_digit.inc

Source group: `group-020021-0c5c5d6ec557`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenRegisterInfo.inc`

**Purpose**
- Auto-generated ARM register metadata for Capstone/LLVM MC layer.
- Defines register IDs, register classes, subregister indices, and large lookup tables used by register-info runtime logic.

**Important symbols/config**
- `GET_REGINFO_ENUM`: emits:
  - register enum (`ARM_APSR`, `ARM_R0`, `ARM_Q0`, composite regs like `ARM_D0_D2`, etc.)
  - register class IDs (`ARM_GPRRegClassID`, `ARM_DPRRegClassID`, …)
  - subreg IDs (`ARM_dsub_0`, `ARM_gsub_1`, `ARM_ssub_*`, …)
- `GET_REGINFO_MC_DESC`: emits data arrays:
  - `ARMRegDiffLists`, `ARMSubRegIdxLists`, `ARMRegDesc`
  - per-class register arrays + bitsets
  - `ARMMCRegisterClasses[]` registry.

**Dependencies**
- MC-layer types: `MCPhysReg`, `MCRegisterDesc`, `MCRegisterClass`.
- Consumed by `MCRegisterInfo` helpers (`getSubReg`, class membership, super/subreg traversal).

**Integration role**
- Core source of truth for ARM register topology used by disassembly printing and operand modeling.
- `ARMInstPrinter.c` depends on class/subreg IDs like `ARM_GPRRegClassID`, `ARM_gsub_0`.

**Risks**
- Generated numeric tables are opaque; manual edits are error-prone and should be avoided.
- Any drift from matching generated instruction tables can break register decoding/printing subtly.

**Study notes**
- Treat as generated data, not business logic.
- For behavior debugging, follow consumers (`MCRegisterInfo_*` and printer code), not raw arrays.

---

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenRegisterName.inc`

**Purpose**
- Auto-generated register-name mapper: `getRegisterName(unsigned RegNo)`.

**Important symbols/config**
- `AsmStrs` + `RegAsmOffset[]`: compact string table + offsets.
- Returns `AsmStrs + RegAsmOffset[RegNo-1]`.
- `#ifndef CAPSTONE_DIET`: disabled in diet builds (`NULL` return).

**Dependencies**
- Requires register numbering consistency with `ARMGenRegisterInfo.inc`.

**Integration role**
- Default textual register naming used by ARM instruction printer (`printRegName` via `handle->get_regname`).

**Risks**
- No explicit bounds check on `RegNo`; callers must provide valid IDs.
- In `CAPSTONE_DIET`, callers must tolerate `NULL`.

**Study notes**
- Normal naming may include alias-style names (`sl`, `fp`, `ip`) instead of pure numeric forms.

---

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenRegisterName_digit.inc`

**Purpose**
- Alternate auto-generated register-name mapper with more numeric register style (`getRegisterName_digit`).

**Important symbols/config**
- Same compressed structure (`AsmStrs`, `RegAsmOffset`), different string content.
- Used when syntax mode requests no alias register names.

**Dependencies**
- Same register enum mapping contract as normal name table.

**Integration role**
- Selected by `ARM_getRegName()` in `ARMInstPrinter.c` when `CS_OPT_SYNTAX_NOREGNAME` is enabled.

**Risks**
- Same `RegNo` validity and `CAPSTONE_DIET` concerns as above.
- Mixed alias/non-alias expectations can confuse downstream tooling if mode is not explicit.

**Study notes**
- Compare with non-digit variant when investigating name differences in disassembly output.

---

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenSubtargetInfo.inc`

**Purpose**
- Auto-generated enum index space for ARM architecture versions, features, and CPU models.

**Important symbols/config**
- Enum entries like `ARM_ARMv7a`, `ARM_FeatureDSP`, `ARM_FeatureMClass`, `ARM_ProcA53`, etc.
- These values function as feature-bit indices.

**Dependencies**
- Feature checks in printer/helpers rely on these IDs (`ARM_getFeatureBits(..., ARM_FeatureX)` style).

**Integration role**
- Enables feature-gated printing decisions (system registers, barrier options, DSP-only fields).

**Risks**
- IDs are positional and generated; reordering/regeneration must stay synchronized with feature-bit producers.

**Study notes**
- Think of this as ABI between generated target description and runtime feature queries.

---

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMGenSystemRegister.inc`

**Purpose**
- Auto-generated ARM system-register and banked-register metadata plus lookup helpers.

**Important symbols/config**
- `BankedRegValues` enum.
- `MClassSysRegsList[]`: names, `ARM_SYSREG_*`, encodings, required features.
- `BankedRegsList[]`: banked reg name/id/encoding.
- Lookup APIs:
  - `lookupMClassSysRegByM2M3Encoding8`
  - `lookupMClassSysRegByM1Encoding12`
  - `lookupBankedRegByEncoding`
- Uses sorted `IndexType` arrays + `binsearch_IndexTypeEncoding`.

**Dependencies**
- Depends on feature enums (`ARM_FeatureDSP`, `ARM_HasV8MBaselineOps`, etc.).
- Consumed directly by `ARMInstPrinter.c` (`printMSRMaskOperand`, `printBankedRegOperand`).

**Integration role**
- Converts encoded SYS/Banked register fields to canonical names and Capstone `ARM_OP_SYSREG` detail values.

**Risks**
- Feature gating correctness is critical; wrong feature set may print invalid names.
- Lookup assumes sorted index tables.

**Study notes**
- Good entry point for debugging MRS/MSR textual mismatches.

---

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMInstPrinter.c`

**Purpose**
- Main ARM instruction-to-assembly printer plus rich detail-population logic for Capstone ARM backend.

**Important symbols/config**
- Includes generated tables:
  - `ARMGenSubtargetInfo.inc`, `ARMGenSystemRegister.inc`
  - `ARMGenInstrInfo.inc`, `ARMGenAsmWriter.inc`
  - register-name tables.
- Core APIs:
  - `ARM_printInst(...)` (main emit path)
  - `ARM_post_printer(...)` (post-fix metadata: writeback, post-index, flags, cc).
  - `ARM_getRegName(...)` (switch name table mode).
- Numerous operand/addressing printers (`printAddrMode*`, `printVectorList*`, `printMSRMaskOperand`, etc.).
- Detail-mode tracking:
  - `MI->flat_insn->detail->arm.operands[...]`
  - `MI->ac_idx` + `ARM_get_op_access()`
  - memory operand staging via `set_mem_access`.

**Dependencies**
- ARM backend headers (`ARMAddressingModes.h`, `ARMBaseInfo.h`, `ARMDisassembler.h`, `ARMMapping.h`).
- MC core (`MCInst`, `MCRegisterInfo`, `SStream`).
- Generated register/subtarget/system-register metadata.

**Integration role**
- Final textual rendering layer for ARM disassembly.
- Bridges decoded MC operands to:
  - human-readable assembly syntax
  - Capstone semantic detail struct (regs read/write, mem operands, shifts, cc, writeback, sysregs, vector metadata).

**Risks**
- Many hand-maintained opcode special cases (push/pop canonicalization, writeback lists, update-flags fixes) can drift from generated instruction metadata.
- `ac_idx` bookkeeping is fragile; wrong increment can corrupt per-operand access tags.
- `CAPSTONE_DIET` paths suppress names/access helpers; callers must handle reduced detail.
- Commented FIXME notes potential structural limits (e.g., large register lists).

**Study notes**
- For bugs, trace in this order:
  1. `ARM_printInst` opcode special-case path,
  2. tablegen printer fallback,
  3. per-operand helper updating `detail->arm`,
  4. `ARM_post_printer` metadata corrections.

---

## `sources/gaming/wine/libs/capstone/arch/ARM/ARMInstPrinter.h`

**Purpose**
- Public interface for ARM instruction printer module.

**Important symbols/config**
- Exposes:
  - `ARM_printInst`
  - `ARM_post_printer`
  - `ARM_getRegName`
  - detail helpers: `ARM_addVectorDataType`, `ARM_addVectorDataSize`, `ARM_addReg`, `ARM_addUserMode`, `ARM_addSysReg`.

**Dependencies**
- MC and stream headers (`MCInst.h`, `MCRegisterInfo.h`, `SStream.h`).

**Integration role**
- Contract consumed by ARM backend/disassembly pipeline to emit text and attach semantic detail.

**Risks**
- API assumes callers provide valid `MCInst`/detail context; no defensive validation at interface boundary.

**Study notes**
- Keep this header stable; most behavioral complexity is intentionally inside `ARMInstPrinter.c`.

