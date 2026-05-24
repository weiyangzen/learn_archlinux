# Research: sources/virtualization-containers/qemu/target/or1k/interrupt_helper.c

Source group: `group-036741-a7f40cd3d38f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/or1k/Kconfig`
- **Purpose:** Enables the OpenRISC target in QEMU build config.
- **Key config:** `config OR1K`, `select DEVICE_TREE` (explicit dependency for `boot.c` path outside this snippet).
- **Dependencies:** QEMU Kconfig system; device-tree support.
- **Integration role:** Build-time gate for all `target/or1k` code.
- **Risks:** Minimal; incorrect `select` relationships can break target boot wiring.
- **Study notes:** Trace where `CONFIG_OR1K` is consumed in meson/target registration.

### `sources/virtualization-containers/qemu/target/or1k/cpu-param.h`
- **Purpose:** Defines architecture-wide CPU/memory geometry constants.
- **Key symbols:** `TARGET_PAGE_BITS 13` (8 KiB pages), `TARGET_VIRT_ADDR_SPACE_BITS 32`.
- **Dependencies:** Used by MMU/TLB/page helpers and target-page logic.
- **Integration role:** Fundamental assumptions for address translation and TB/page alignment.
- **Risks:** Any mismatch with MMU emulation or guest ABI causes hard-to-debug faults.
- **Study notes:** Cross-check with `mmu.c` use of `TARGET_PAGE_MASK/SIZE`.

### `sources/virtualization-containers/qemu/target/or1k/cpu-qom.h`
- **Purpose:** QOM-facing type declarations for OpenRISC CPU objects.
- **Key symbols:** `TYPE_OPENRISC_CPU`, `OBJECT_DECLARE_CPU_TYPE`, `OPENRISC_CPU_TYPE_NAME(model)`.
- **Dependencies:** QEMU object model (`hw/core/cpu.h`).
- **Integration role:** Connects model names (e.g., `"or1200-or1k-cpu"`) to runtime type system.
- **Risks:** Type-name macro mistakes break CPU model lookup/instantiation.
- **Study notes:** Pair with `openrisc_cpu_class_by_name` in `cpu.c`.

### `sources/virtualization-containers/qemu/target/or1k/cpu.c`
- **Purpose:** CPU class/model registration, reset/realize hooks, TB-state extraction, IRQ wiring, and TCG op tables.
- **Key symbols/config:** `openrisc_tcg_ops`, `openrisc_sysemu_ops`, `openrisc_cpu_reset_hold`, model init fns (`or1200_initfn`, `openrisc_any_initfn`), MMU index resolver.
- **Dependencies:** TCG core, CPU exec/reset pipeline, softfloat status setup, system-only clock/PIC paths.
- **Integration role:** Central glue between OpenRISC architectural state (`env`) and QEMU execution framework.
- **Risks:** Reset defaults (`pc=0x100`, SR bits, FP NaN rules) directly affect guest boot/compatibility; IRQ bitmap logic and TB flags must stay consistent with translator.
- **Study notes:** Verify alignment between `openrisc_get_tb_cpu_state` flags and `translate.c` expectations.

### `sources/virtualization-containers/qemu/target/or1k/cpu.h`
- **Purpose:** Main architectural state and constants header for OpenRISC target.
- **Key symbols/config:** `CPUOpenRISCState`, exception enums (`EXCP_*`), SR/UPR/CPUCFGR/MMU/FPU bitfields, TLB layout (`TLB_SIZE=128`), helpers `cpu_get_sr/cpu_set_sr`.
- **Dependencies:** CPU/QOM headers, interrupt framework, softfloat status type.
- **Integration role:** Shared contract across translator, helpers, MMU, interrupt/exception, migration, and gdbstub.
- **Risks:** Large macro/bitfield surface area; SR stored in split internal form (`sr_f`, `sr_cy`, `sr_ov`) can drift if callers bypass `cpu_get_sr/cpu_set_sr`.
- **Study notes:** Keep a map of which fields are resettable vs preserved (`end_reset_fields` marker).

### `sources/virtualization-containers/qemu/target/or1k/disas.c`
- **Purpose:** Instruction disassembly printer for OpenRISC.
- **Key symbols/config:** `print_insn_or1k`, generated `decode()` include, `INSN`/`FP_INSN` macro families.
- **Dependencies:** GNU disassembler interfaces (`disassemble_info`), generated decoder from `insns.decode`.
- **Integration role:** Used by monitor/debug/disassembly paths (`cc->disas_set_info` in `cpu.c`).
- **Risks:** Formatting/operand decoding mismatches can mislead debugging; unknown insns fall back to `.long`.
- **Study notes:** Compare trans_* printers with `translate.c` trans_* semantics for parity checks.

### `sources/virtualization-containers/qemu/target/or1k/exception.c`
- **Purpose:** Minimal exception raise primitive.
- **Key symbols:** `raise_exception(OpenRISCCPU*, uint32_t)`.
- **Dependencies:** `CPUState.exception_index`, `cpu_loop_exit`.
- **Integration role:** Common exit path used by helpers when synchronous traps occur.
- **Risks:** No validation of exception code; caller must pass valid `EXCP_*`.
- **Study notes:** Follow all `raise_exception` callsites (`sys_helper`, `exception_helper`).

### `sources/virtualization-containers/qemu/target/or1k/exception.h`
- **Purpose:** Public declaration for exception raising helper.
- **Key symbols:** `G_NORETURN void raise_exception(...)`.
- **Dependencies:** `cpu.h`.
- **Integration role:** Cross-module interface for translator helpers.
- **Risks:** Low; semantic contract is “set exception + leave execution loop”.
- **Study notes:** None beyond call graph usage.

### `sources/virtualization-containers/qemu/target/or1k/exception_helper.c`
- **Purpose:** TCG helper entrypoints for exception and overflow/carry-triggered range traps.
- **Key symbols:** `HELPER(exception)`, `HELPER(ove_cy)`, `HELPER(ove_ov)`, `HELPER(ove_cyov)`.
- **Dependencies:** helper-proto ABI, `GETPC()`, `cpu_loop_exit_restore`.
- **Integration role:** Invoked from translated arithmetic paths when `SR_OVE` semantics require trap behavior.
- **Risks:** Correct PC restoration is critical for precise exceptions.
- **Study notes:** Check interplay with `translate.c` `gen_ove_*` gates.

### `sources/virtualization-containers/qemu/target/or1k/fpu_helper.c`
- **Purpose:** Softfloat-backed FP operations, FP status updates, and FP exception raising.
- **Key symbols/config:** `ieee_ex_to_openrisc`, `HELPER(update_fpcsr)`, `cpu_set_fpcsr`, `helper_float_*_{s,d}`, `HELPER(itof*/ftoi*/stod/dtos)`.
- **Dependencies:** QEMU softfloat library and `float_status` in CPU env.
- **Integration role:** Runtime backend for FP instructions emitted in `translate.c`.
- **Risks:** FP exception mapping/rounding mode must match OpenRISC spec; `madd` intentionally non-fused (compat choice) can differ from strict IEEE fused expectations.
- **Study notes:** Validate `FPCSR` bit behavior against architecture manuals and existing tests.

### `sources/virtualization-containers/qemu/target/or1k/gdbstub.c`
- **Purpose:** GDB register read/write mapping for OpenRISC.
- **Key symbols/config:** register map `0-31` GPR, `32=PPC`, `33=NPC/PC`, `34=SR`.
- **Dependencies:** gdbstub helper API (`gdb_get_reg32`, `ldl_be_p`), SR accessors.
- **Integration role:** Debugger-facing state introspection/mutation.
- **Risks:** Partial register exposure (only core subset) and delayed-branch handling when writing PC (`dflag` reset) can affect debug stepping behavior.
- **Study notes:** Compare with `or1k-core.xml` declared in `cpu.c`.

### `sources/virtualization-containers/qemu/target/or1k/helper.h`
- **Purpose:** Declares TCG helper signatures/flags consumed by generated helper glue.
- **Key symbols/config:** `DEF_HELPER_FLAGS_*` for exception, FP math/compare/conversion, `rfe`, `mtspr/mfspr`.
- **Dependencies:** TCG helper generation pipeline (`helper-info.c.inc` in translator).
- **Integration role:** ABI contract between translated ops and C helper implementations.
- **Risks:** Signature drift between declarations and implementations causes build/runtime breakage.
- **Study notes:** Keep synchronized with `*_helper.c` function names and argument widths.

### `sources/virtualization-containers/qemu/target/or1k/insns.decode`
- **Purpose:** Decodetree specification for OpenRISC instruction encodings and operand formats.
- **Key symbols/config:** argument formats (`&dab`, `&load`, pair formats), opcode patterns for system/branch/memory/ALU/FP/DP groups.
- **Dependencies:** QEMU `decodetree` generator; consumed by both disassembler and translator.
- **Integration role:** Single source of truth for bit-level decode.
- **Risks:** Encoding conflicts or field mistakes propagate into both execution and disassembly.
- **Study notes:** Useful anchor for auditing unsupported/feature-gated ops in `translate.c`.

### `sources/virtualization-containers/qemu/target/or1k/interrupt.c`
- **Purpose:** Handles exception/interrupt entry and interrupt-request arbitration.
- **Key symbols/config:** `openrisc_cpu_do_interrupt`, `openrisc_cpu_exec_interrupt`, vector calculation (`exception << 8`, `EVBAR`, `SR_EPH`), plugin callbacks.
- **Dependencies:** CPU state, logging, plugin callback API.
- **Integration role:** Architectural trap entry implementation for both synchronous exceptions and async IRQ/timer events.
- **Risks:** SR/PMR bit manipulation sequence defines privilege and MMU behavior post-trap; delay-slot (`SR_DSX`, `epcr` adjust) handling is correctness-sensitive.
- **Study notes:** Compare with `HELPER(rfe)` return path and spec-defined EPCR semantics.

### `sources/virtualization-containers/qemu/target/or1k/interrupt_helper.c`
- **Purpose:** Implements `l.rfe` helper behavior.
- **Key symbols:** `HELPER(rfe)` restores `pc=epcr`, clears lock, restores SR from `esr`.
- **Dependencies:** `cpu_set_sr`.
- **Integration role:** Trap return primitive used by translator.
- **Risks:** Minimal, but correctness is central to exception nesting/return.
- **Study notes:** Verify with interrupt entry mutations in `interrupt.c`.

### `sources/virtualization-containers/qemu/target/or1k/machine.c`
- **Purpose:** VM migration serialization/deserialization for OpenRISC CPU state.
- **Key symbols/config:** `vmstate_env`, `vmstate_openrisc_cpu`, custom `vmstate_sr` (`get_sr`/`put_sr`), TLB/timer/PIC fields, `cpu_post_load`.
- **Dependencies:** QEMU migration VMState framework.
- **Integration role:** Ensures live migration/savevm compatibility for architectural and device-adjacent CPU state.
- **Risks:** Versioned layout changes are high-risk for migration compatibility; custom SR packing must remain aligned with internal split-SR representation.
- **Study notes:** Track `version_id` changes carefully when modifying `CPUOpenRISCState`.

### `sources/virtualization-containers/qemu/target/or1k/meson.build`
- **Purpose:** Build wiring for OpenRISC target sources.
- **Key config:** `decodetree.process('insns.decode')`, split source sets for common/user/system builds.
- **Dependencies:** Meson source-set infra and target registration maps.
- **Integration role:** Controls which modules compile for user-mode vs system-mode emulation.
- **Risks:** Misclassification (user vs system) causes link errors or missing functionality.
- **Study notes:** Note that `gdbstub.c` is included in both user and common-system sets.

### `sources/virtualization-containers/qemu/target/or1k/mmu.c`
- **Purpose:** TLB/MMU translation logic and fault classification.
- **Key symbols/config:** `get_phys_mmu`, `openrisc_cpu_tlb_fill`, `openrisc_cpu_get_phys_addr_debug`, protection bits (`UXE/SXE/URE/SRE/UWE/SWE`), exceptions (`IPF/DPF/ITLBMISS/DTLBMISS`).
- **Dependencies:** target page macros, TLB APIs (`tlb_set_page`), CPU exception loop-exit.
- **Integration role:** Backend for memory access checks during translated execution and debugger address translation.
- **Risks:** Combined ITLB/DTLB permission logic is subtle; wrong match/valid/right computation causes silent memory protection bugs.
- **Study notes:** Reconcile MMU index selection in `cpu.c` with this file’s supervisor/user checks.

### `sources/virtualization-containers/qemu/target/or1k/sys_helper.c`
- **Purpose:** Implements system SPR read/write instructions (`mfspr/mtspr`) and side effects.
- **Key symbols/config:** `TO_SPR(group, number)`, user/privilege checks, SPR cases for SR/NPC/EVBAR/TLB/PIC/TTMR/PMR/MAC/etc.
- **Dependencies:** exception path, TLB flush APIs, timer/interrupt control, machine SMP info, unwind APIs.
- **Integration role:** Central control-register emulation and privileged state transition mechanism.
- **Risks:** Very high surface area; incorrect SPR side effect ordering (flushes, interrupt toggles, timer mode changes, PC exits) can break guest kernels.
- **Study notes:** Prioritize validating SR/NPC writes, TLB MR writes with flush behavior, and TTMR IP-bit semantics.

### `sources/virtualization-containers/qemu/target/or1k/translate.c`
- **Purpose:** TCG translator from OpenRISC instructions to QEMU IR, including decode dispatch and TB control flow.
- **Key symbols/config:** `DisasContext`, `openrisc_tr_ops`, `decode-insns.c.inc`, instruction `trans_*` handlers, delayed-branch state machine, helper calls from `helper.h`.
- **Dependencies:** TCG ops, translator framework, helper ABI, CPU TB flags (`TB_FLAGS_*`), MMU index API.
- **Integration role:** Execution core: defines instruction semantics, exception timing, branching behavior, and feature gating (`check_v1_3`, `check_of32s`, `check_of64a32s`).
- **Risks:** Highest correctness risk area; delayed-branch handling, R0 special-casing, overflow exception gating, and FP pair register bounds must match ISA precisely.
- **Study notes:** Audit in passes: integer ALU flags, branch/delay-slot transitions, SPR instructions that force TB exit, then FP/DP gating against `cpucfgr/avr`.

