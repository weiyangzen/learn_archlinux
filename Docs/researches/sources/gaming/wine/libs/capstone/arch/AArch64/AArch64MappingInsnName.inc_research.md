# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnName.inc

Source group: `group-020019-2a6beb9931ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64InstPrinter.c`
- **Purpose:** Core AArch64 text printer for Capstone: converts decoded `MCInst` into asm text and fills `cs_insn.detail.arm64` operands/metadata.
- **Important symbols/config:** `AArch64_printInst`, `AArch64_post_printer`, `printOperand`, `printShifter`, `printSysAlias`, `set_mem_access`, `set_sme_index`; gated by `CAPSTONE_HAS_ARM64`, with reduced behavior under `CAPSTONE_DIET`.
- **Dependencies:** Generated LLVM/Capstone tables (`AArch64GenAsmWriter.inc`, `AArch64GenRegisterName.inc`, `AArch64GenInstrInfo.inc`, register info), mapping helpers (`AArch64_map_insn`, `AArch64_map_sys_op`, `AArch64_map_vregister`), addressing-mode decoders, `MCInst`/`MCOperand` APIs.
- **Integration role:** Sits between disassembler output (`MCInst`) and public API output (`mnemonic/op_str + detailed operand model`). Also canonicalizes aliases (e.g., bitfield aliases, `mov` aliases, SYS/TLBI/AT/DC/IC aliases) and updates public instruction IDs.
- **Risks:** Manual `op_count`/`ac_idx` bookkeeping is fragile; long opcode switch blocks are hard to maintain; multiple architecture hacks (SME/SVCR/system-register naming) can drift from spec; some code paths are dead/awkward (e.g., `printPrefetchOp` early returns make fallback block unreachable); string surgery in `printMatrixTileVector` is easy to break.
- **Study notes:** Read in this order: `AArch64_printInst` alias flow -> operand printers (`print*`) -> detail side effects -> `AArch64_post_printer` writeback/post-index fixups. Track `MI->csh->doing_mem`/`doing_SME_Index` state carefully.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64InstPrinter.h`
- **Purpose:** Public interface for AArch64 instruction printing.
- **Important symbols/config:** `AArch64_printInst`, `AArch64_post_printer`.
- **Dependencies:** `MCInst.h`, `MCRegisterInfo.h`, `SStream.h`.
- **Integration role:** Included by module init and disassembler pipeline to bind printer callbacks.
- **Risks:** Minimal; API stability matters because function pointers are wired at runtime.
- **Study notes:** Use as entrypoint map for where printing and post-processing hook in.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64Mapping.c`
- **Purpose:** Maps internal AArch64 IDs/registers/system ops to public Capstone enums/names and provides operand-access/reg-access metadata logic.
- **Important symbols/config:** `AArch64_reg_name`, `AArch64_get_insn_id`, `AArch64_insn_name`, `AArch64_group_name`, `AArch64_map_insn`, `AArch64_map_vregister`, `AArch64_map_sys_op`, `AArch64_get_op_access`, `AArch64_reg_access`, plus `arm64_op_add*` helpers.
- **Dependencies:** Auto-generated mapping includes (`AArch64MappingInsn.inc`, `AArch64MappingInsnName.inc`, `AArch64MappingInsnOp.inc`, `AArch64GenRegisterV.inc`), `utils.h` helpers (`insn_find`, `id2name`, `name2id`, array helpers).
- **Integration role:** Shared by printer and API-facing layers: resolves names, public IDs, implicit regs/groups, operand access flags, and final register read/write sets.
- **Risks:** Table/enumeration sync is critical; `AArch64_map_insn` is linear search; `AArch64_map_vregister` indexing is sensitive to invalid `r`; reg-access correctness depends on both implicit tables and explicit operand filling from printer.
- **Study notes:** Treat this file as the “public semantic bridge” after decoding; verify generated tables first when name/id mismatches appear.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64Mapping.h`
- **Purpose:** Declarations for AArch64 mapping and operand-detail helper APIs.
- **Important symbols/config:** Mapping/name functions, `arm64_op_add*`, operand access query, `AArch64_reg_access`.
- **Dependencies:** `capstone/capstone.h`, `MCInst` types via transitive includes.
- **Integration role:** Contract between printer/module code and mapping implementation.
- **Risks:** Header/API drift vs implementation can silently break runtime callback wiring.
- **Study notes:** Good quick index of what mapping services exist for AArch64 backend.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnName.inc`
- **Purpose:** Auto-generated string table of public instruction mnemonics in enum order.
- **Important symbols/config:** Literal mnemonic list used by `insn_name_maps`.
- **Dependencies:** Must match `arm64_insn` enum ordering and generated instruction data.
- **Integration role:** Powers `AArch64_insn_name` and reverse name->id mapping (`AArch64_map_insn`).
- **Risks:** Any enum/order mismatch corrupts name resolution and alias re-mapping.
- **Study notes:** Do not hand-edit; regenerate from upstream generator when instruction set changes.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64Module.c`
- **Purpose:** Backend module bootstrap/wiring for AArch64 in Capstone.
- **Important symbols/config:** `AArch64_global_init`, `AArch64_option`.
- **Dependencies:** Disassembler (`AArch64_getInstruction`), printer (`AArch64_printInst`/`AArch64_post_printer`), mapping callbacks, `AArch64_init` register metadata.
- **Integration role:** Registers all AArch64 function pointers into `cs_struct`; sets mode option handling.
- **Risks:** `mri` allocation has no explicit failure path; lifecycle/freeing of `printer_info` depends on core framework; options currently only handle `CS_OPT_MODE`.
- **Study notes:** This is the backend “composition root”; useful first stop when tracing callback dispatch.

### FILE: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64Module.h`
- **Purpose:** Declarations for AArch64 module initialization/option hooks.
- **Important symbols/config:** `AArch64_global_init`, `AArch64_option`.
- **Dependencies:** `utils.h` for Capstone core types.
- **Integration role:** Exposes backend entrypoints to Capstone core.
- **Risks:** Minimal; signature mismatch would break backend registration at compile time.
- **Study notes:** Small but central for build-time backend registration.

