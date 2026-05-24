# Research: sources/virtualization-containers/qemu/target/avr/translate.c

Source group: `group-036697-251fdc769ccf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/avr/Kconfig`
- **Purpose:** Declares AVR target toggle in QEMU’s Kconfig layer.
- **Important symbols/configuration:** `config AVR` as a `bool` gate; no defaults or dependencies declared here.
- **Dependencies:** Consumed by higher-level QEMU build/config logic.
- **Integration role:** Minimal entry point that enables the AVR target subtree when selected.
- **Risks:** Since it is bare, constraints must be enforced elsewhere (possible misconfiguration if upstream assumptions change).
- **Study notes:** Trace where `CONFIG_AVR` is referenced to understand full enablement path.

## `sources/virtualization-containers/qemu/target/avr/cpu-param.h`
- **Purpose:** Defines target-wide architectural sizing constants.
- **Important symbols/configuration:** `TARGET_PAGE_BITS 10` (1 KiB pages), `TARGET_VIRT_ADDR_SPACE_BITS 24` (24-bit VA model).
- **Dependencies:** QEMU generic MMU/TLB/page helpers.
- **Integration role:** Shapes page math and address-space assumptions across translation and TLB fill.
- **Risks:** Mismatch with AVR addressing semantics would break TB page-boundary handling and memory mapping.
- **Study notes:** Cross-check with `helper.c` TLB logic and `OFFSET_*` layout.

## `sources/virtualization-containers/qemu/target/avr/cpu-qom.h`
- **Purpose:** QOM type declarations for AVR CPU objects.
- **Important symbols/configuration:** `TYPE_AVR_CPU`, `OBJECT_DECLARE_CPU_TYPE(AVRCPU, AVRCPUClass, AVR_CPU)`, model naming macros.
- **Dependencies:** QEMU object model (`hw/core/cpu.h`).
- **Integration role:** Enables type registration, casting, and model-specific type names (`avr5-avr-cpu`, etc.).
- **Risks:** Type-name conventions are strict; mismatch breaks object creation by CPU model string.
- **Study notes:** Follow into `cpu.c` type table and `class_by_name`.

## `sources/virtualization-containers/qemu/target/avr/cpu.c`
- **Purpose:** Core AVR CPU object/class behavior, reset/realize, TCG hooks, model feature presets.
- **Important symbols/configuration:**
- `avr_cpu_set_pc/get_pc`: converts between byte-addressed external PC and internal word PC (`pc_w`).
- `avr_get_tb_cpu_state`: TB flags include `TB_FLAGS_FULL_ACCESS` and `TB_FLAGS_SKIP`.
- `avr_cpu_reset_hold`: initializes architectural state, stack pointer from `init-sp`.
- `avr_tcg_ops`/`avr_sysemu_ops`: binds translation, interrupt, tlb, halt/work callbacks.
- `avr_avr5_initfn`, `avr_avr51_initfn`, `avr_avr6_initfn`: feature bitmasks per core family.
- **Dependencies:** QEMU CPU core, TCG execution, memory regions, disassembler, gdb/migration hooks declared in other AVR files.
- **Integration role:** Central glue between QOM CPU device and execution backend.
- **Risks:**
- Interrupt/work logic depends on `sregI`; incorrect skip/interrupt interactions can cause subtle execution drift.
- Dump output appears to have questionable flag rendering (`N` and `C` display chars look inconsistent), which can mislead debugging.
- **Study notes:** Read alongside `cpu.h` (state layout), `helper.c` (runtime behavior), and `translate.c` (TB flag production/consumption).

## `sources/virtualization-containers/qemu/target/avr/cpu.h`
- **Purpose:** Primary AVR target interface and architectural state definition.
- **Important symbols/configuration:**
- Address-space split: `MMU_CODE_IDX`, `MMU_DATA_IDX`; `OFFSET_CODE`, `OFFSET_DATA`, `OFFSET_IO_REGISTERS`.
- `CPUAVRState`: PC/flags/register file/SP/segments/interrupts/features.
- `AVRFeature` enum and helpers `avr_feature`, `set_avr_feature`.
- Exception macros `EXCP_RESET`, `EXCP_INT(n)`.
- Inline SREG pack/unpack helpers.
- **Dependencies:** QEMU CPU/memory/interrupt subsystems.
- **Integration role:** Shared contract across translate, helper, gdbstub, migration, disassembly.
- **Risks:**
- Feature bits use `1U << feature`; safe now but brittle if enum ever exceeds 31 on 32-bit mask semantics.
- Mixed word/byte PC convention requires consistent conversion everywhere.
- **Study notes:** Treat this file as the architectural truth source for all AVR target modules.

## `sources/virtualization-containers/qemu/target/avr/disas.c`
- **Purpose:** AVR instruction disassembly printer using generated decoder.
- **Important symbols/configuration:**
- `DisasContext` with cached next word for multiword opcodes.
- `decode_insn` from `decode-insn.c.inc`.
- `avr_print_insn` reads 16-bit opcode (+optional extension word), prints mnemonic/operands.
- Mnemonic tables for BRxx/BSET/BCLR variants.
- **Dependencies:** Binutils disassembler interface (`disassemble_info`), generated decode tree.
- **Integration role:** Used by monitor/debug/disassembly tooling via `cc->disas_set_info`.
- **Risks:**
- Depends on decode generation consistency with translator.
- Some mnemonic tables look suspicious (duplicate `SEZ/CLZ` entries), potential display inaccuracy.
- **Study notes:** Compare emitted text with AVR ISA docs and with translator opcode handlers for parity.

## `sources/virtualization-containers/qemu/target/avr/gdbstub.c`
- **Purpose:** AVR register mapping for GDB remote protocol and breakpoint normalization.
- **Important symbols/configuration:**
- Register numbering: `r0..r31`, `SREG=32`, `SP=33`, `PC=34`.
- PC conversion between byte PC and internal `pc_w`.
- `avr_cpu_gdb_adjust_breakpoint`: folds data-space-looking addresses back into code space via `% OFFSET_DATA`.
- **Dependencies:** QEMU gdbstub helpers and CPU state helpers.
- **Integration role:** Enables practical source-level/debugger control for AVR guest.
- **Risks:** Address coercion is heuristic for GDB quirks; edge cases near mapping boundaries should be validated.
- **Study notes:** Verify register XML (`avr-cpu.xml` referenced in `cpu.c`) matches this numbering.

## `sources/virtualization-containers/qemu/target/avr/helper.c`
- **Purpose:** Runtime helpers for interrupts, MMU/TLB mapping, special instruction behavior, and register-mapped I/O traps.
- **Important symbols/configuration:**
- `avr_cpu_exec_interrupt` and `avr_cpu_do_interrupt`: interrupt arbitration, stack push of return PC size-aware, clear `I` flag.
- `avr_cpu_tlb_fill`: maps code accesses to `OFFSET_CODE` (RX) and data accesses to `OFFSET_DATA` (RW).
- `avr_cpu_reg1`/`avr_cpu_reg2` memory regions: reads for CPU-register windows; writes trap into helper path.
- `helper_fullwr`: resolves writes that may target core regs/SREG/SP/segment regs.
- Helpers for `sleep`, `debug`, `break`, `unsupported`, `wdr`.
- **Dependencies:** TCG CPU ops, tlb/page interfaces, plugin callback API.
- **Integration role:** Bridges translated code semantics with QEMU memory/interrupt runtime.
- **Risks:**
- Comment notes unknown real-hardware behavior for unsupported ops; currently mapped to debug exception.
- Code/data wrap differences are acknowledged elsewhere; memory edge semantics may be incomplete.
- Register-map constants include `EIDN` spelling, which may cause maintainability confusion.
- **Study notes:** Critical file for correctness of stack/interrupt behavior and special register writes.

## `sources/virtualization-containers/qemu/target/avr/helper.h`
- **Purpose:** Declares TCG helper signatures used by generated helper-call glue.
- **Important symbols/configuration:** `DEF_HELPER_*` entries for `wdr`, `debug`, `break`, `sleep`, `unsupported`, `fullwr`.
- **Dependencies:** QEMU helper generation pipeline (`helper-info.c.inc` in translator).
- **Integration role:** Contract between `translate.c` helper calls and `helper.c` implementations.
- **Risks:** Signature drift between declaration and implementation would break translation/runtime ABI.
- **Study notes:** Keep synchronized with helper function prototypes and argument widths.

## `sources/virtualization-containers/qemu/target/avr/insn.decode`
- **Purpose:** Declarative opcode decode spec for decodetree; source of generated `decode-insn.c.inc`.
- **Important symbols/configuration:**
- Field extractors (`%rd`, `%rr`, `%imm*`, `%ldst_*`), transform functions (`to_regs_*`, `append_16`, `next_word`).
- Operand templates (`@op_rd_rr`, etc.).
- Full opcode map across arithmetic/branch/data-transfer/bit/control groups.
- **Dependencies:** QEMU `decodetree.process` generator and matching transform helpers in `translate.c`/`disas.c`.
- **Integration role:** Single decode authority shared by translator and disassembler.
- **Risks:** Any mismatch between decode spec and trans_* coverage leads to unsupported traps or wrong mnemonic output.
- **Study notes:** Best entry point for ISA coverage audit and missing-instruction tracking.

## `sources/virtualization-containers/qemu/target/avr/machine.c`
- **Purpose:** VM migration serialization for AVR CPU state.
- **Important symbols/configuration:**
- Custom VMStateInfo for packed SREG (`vms_sreg`) and segment registers (`vms_ramp*`, `vms_eind`) storing only top byte.
- `vms_avr_cpu` versioned state description (`version_id = 1`) with core fields (`pc_w`, `sp`, `skip`, `r[]`, flags/segments).
- **Dependencies:** QEMU migration/vmstate framework.
- **Integration role:** Ensures save/restore fidelity of architectural state across migration/snapshots.
- **Risks:** Omitted fields (e.g., pending interrupts/features/fullacc) may be intentional but are migration-compatibility considerations.
- **Study notes:** Validate whether non-migrated transient state is safely reconstructible after restore.

## `sources/virtualization-containers/qemu/target/avr/meson.build`
- **Purpose:** Build orchestration for AVR target sources and generated decoder.
- **Important symbols/configuration:**
- `decodetree.process('insn.decode', --decode decode_insn --insnwidth 16)`.
- `avr_ss` includes `translate.c`, `helper.c`, `cpu.c`, `disas.c` plus generated decode.
- `avr_common_system_ss` includes `gdbstub.c`, `machine.c`.
- Target registration maps for `target_arch`, `target_system_arch`, `target_common_system_arch`.
- **Dependencies:** Meson source sets and QEMU decodetree tooling.
- **Integration role:** Connects AVR codegen and source compilation into the global QEMU build.
- **Risks:** Wrong source-set placement can break system-only features (gdb/migration) or target builds.
- **Study notes:** Useful for understanding which files are common-vs-system-only in build graph.

## `sources/virtualization-containers/qemu/target/avr/translate.c`
- **Purpose:** Main AVR TCG translator from decoded AVR opcodes to QEMU IR.
- **Important symbols/configuration:**
- Global TCG mappings for full CPU state (`pc`, flags, `r[32]`, ramps, `sp`, `skip`).
- `DisasContext` tracks `npc`, memory index, and skip-instruction control flow state.
- Includes generated `decode_insn`; each `trans_*` implements opcode semantics and flag behavior.
- Feature gating via `avr_have_feature`, with unsupported ops routed to helper trap.
- Skip semantics canonicalization (`canonicalize_skip`) and TB boundary logic.
- Special handling for full-access mode (`TB_FLAGS_FULL_ACCESS`) to route register-window writes through helper.
- **Dependencies:** TCG core ops, translator framework, helper calls (`helper.h`), decode generator output.
- **Integration role:** Execution correctness centerpiece; cooperates tightly with `helper.c` (interrupts/memory quirks) and `cpu.c` TB flags.
- **Risks:**
- Large hand-written semantic surface: flag math, stack/PC width behavior, and skip control flow are high regression risk areas.
- Some instructions are explicitly TODO/unimplemented (`DES`, `SPM`, `SPMX`), yielding feature gaps.
- Contains workaround comments for unexpected behavior (e.g., POP path), indicating fragile spots.
- **Study notes:** Prioritize tests around skip + interrupts, call/ret PC width variants, and register-mapped memory writes.

