# Research: sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsnName.inc

Source group: `group-020022-f3787987c84a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMMapping.c`
- **Purpose:** Central ARM metadata bridge from internal decoder IDs to Capstone public instruction IDs, names, groups, register names, branch traits, and register-access details.
- **Important symbols/configuration:**
  - `reg_name_maps` / `reg_name_maps2`: alternate register naming sets (notably `r9/r10/r11/r12` as `sb/sl/fp/ip` vs numeric names).
  - `insns[]` + `find_insn()`: ID lookup table (from `ARMMappingInsn.inc`) with binary search.
  - `ARM_get_insn_id()`: fills `insn->id`, implicit read/write regs, groups, and jump-group augmentation.
  - `insn_name_maps[]` (from `ARMMappingInsnName.inc`) and `group_name_maps[]`.
  - `insn_rel[]`, `insn_blx_rel_to_arm[]`: branch classification helpers.
  - `insn_ops[]` (from `ARMMappingInsnOp.inc`) and `ARM_get_op_access()`.
  - `ARM_reg_access()`: merges implicit + explicit operand-based register access.
  - Heavy `#ifndef CAPSTONE_DIET` gating removes most metadata in diet builds.
- **Dependencies:** `cs_priv.h`, `ARMMapping.h`, generated `ARMGenInstrInfo.inc`, `ARMMappingInsn.inc`, `ARMMappingInsnName.inc`, `ARMMappingInsnOp.inc`, and helpers like `count_positive`, `id2name`, `insn_find`, `arr_exist`, `cs_reg_write`.
- **Integration role:** This is the ARM-side implementation behind `cs_struct` callbacks (`reg_name`, `insn_id`, `insn_name`, `group_name`, `reg_access`) wired in `ARMModule.c`.
- **Risks / caveats:**
  - `find_insn()` uses unsigned return type with `-1` sentinel; works but is brittle/readability-hostile.
  - `ARM_get_insn_id()` appends `ARM_GRP_JUMP` without explicit local bounds check on `groups_count`.
  - Correctness depends on generated tables being sorted and aligned with enum ordering.
- **Study notes:** If investigating wrong mnemonics/groups/access data, start with generated `.inc` files and then validate flow through `ARM_get_insn_id()` and `ARM_reg_access()`.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMMapping.h`
- **Purpose:** Public internal header declaring ARM mapping/query APIs used by ARM disassembler/printer/module glue.
- **Important symbols/configuration:**
  - Name APIs: `ARM_reg_name`, `ARM_reg_name2`, `ARM_insn_name`, `ARM_group_name`.
  - ID/detail API: `ARM_get_insn_id`.
  - Branch helpers: `ARM_rel_branch`, `ARM_blx_to_arm_mode`.
  - Operand/register access APIs: `ARM_get_op_access`, `ARM_reg_access`.
  - `BankedReg` + `lookupBankedRegByEncoding()` declaration for banked system register lookup.
- **Dependencies:** `capstone.h`, `utils.h` for core types (`cs_struct`, `cs_insn`, `cs_regs`, `arm_sysreg`, `bool`, etc.).
- **Integration role:** Contract surface consumed by `ARMModule.c`, printer/disassembler code, and other ARM backend components.
- **Risks / caveats:** Header declares functionality split across multiple source files; when tracing behavior, do not assume all declarations are implemented in `ARMMapping.c`.
- **Study notes:** Keep this as the API index while navigating ARM backend internals.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsnName.inc`
- **Purpose:** Auto-generated mnemonic string table entries for ARM public instruction enums.
- **Important symbols/configuration:** Ordered string literals correspond to `ARM_INS_*` enum order; consumed by `insn_name_maps[]` in `ARMMapping.c` (with leading `NULL` for `ARM_INS_INVALID`).
- **Dependencies:** Depends on stable enum ordering generated elsewhere.
- **Integration role:** Provides `cs_insn_name()` string output for ARM through `ARM_insn_name()`.
- **Risks / caveats:** Any enum/table drift breaks name resolution silently; file is generated, so manual edits are fragile.
- **Study notes:** For mnemonic mismatches, verify generator outputs and enum alignment before touching runtime code.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsnOp.inc`
- **Purpose:** Auto-generated per-internal-instruction operand access matrix (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_IGNORE`) used for ARM register-access reporting.
- **Important symbols/configuration:**
  - Each entry maps one internal opcode variant (ARM/Thumb/Thumb2/NEON/etc.) to up to 7 operand access flags.
  - Many entries are `{0}` (unknown/implicit/not-modeled cases), others precisely annotate read/write behavior.
  - Loaded into `insn_ops[]` and returned by `ARM_get_op_access()`.
- **Dependencies:** `CS_AC_*` flags, internal opcode naming conventions, and the `insns[]` index mapping used by `insn_find()`.
- **Integration role:** Feeds operand-level access data that combines with implicit access in `ARM_reg_access()`, impacting downstream analysis tools.
- **Risks / caveats:**
  - Generated-table quality directly controls accuracy of register-access reporting.
  - Sparse/zeroed entries can produce incomplete access metadata for some instructions.
  - Large generated artifact is hard to review manually; regressions are easy to miss.
- **Study notes:** Validate via targeted disassembly tests on representative opclasses (load/store, branch, system, NEON) rather than line-by-line inspection.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMModule.c`
- **Purpose:** ARM backend module bootstrap and runtime option switching for Capstone.
- **Important symbols/configuration:**
  - `ARM_global_init()`: allocates `MCRegisterInfo`, initializes ARM register info, and wires `cs_struct` callbacks (`printer`, `reg_name`, `insn_id`, `insn_name`, `group_name`, `post_printer`, `reg_access`).
  - Mode-dependent decode function selection: `Thumb_getInstruction` vs `ARM_getInstruction`.
  - `ARM_option()`: handles `CS_OPT_MODE` and `CS_OPT_SYNTAX`; syntax path calls `ARM_getRegName(handle, value)` to switch naming behavior.
- **Dependencies:** `cs_priv.h`, `MCRegisterInfo.h`, `ARMDisassembler.h`, `ARMInstPrinter.h`, `ARMMapping.h`, `ARMModule.h`.
- **Integration role:** Entry point that binds all ARM-specific decoding/printing/mapping logic into the generic Capstone engine instance.
- **Risks / caveats:**
  - No visible null-check after `cs_mem_malloc`; allocation failure behavior depends on broader project guarantees.
  - Mode/syntax correctness depends on callback coherence with mapping/printer state.
- **Study notes:** When ARM behavior differs by mode/syntax, inspect this file first to confirm active disassembler and reg-name selection path.

### FILE: `sources/gaming/wine/libs/capstone/arch/ARM/ARMModule.h`
- **Purpose:** Minimal declaration header for ARM module lifecycle/config entry points.
- **Important symbols/configuration:** `ARM_global_init()`, `ARM_option()`.
- **Dependencies:** `utils.h` for `cs_err`, `cs_struct`, option types.
- **Integration role:** Used by higher-level Capstone initialization/dispatch to activate ARM backend.
- **Risks / caveats:** Small surface but critical: incorrect wiring upstream prevents all ARM backend functionality.
- **Study notes:** Treat as module API boundary; implementation details live in `ARMModule.c`.

