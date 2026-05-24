# Research: sources/virtualization-containers/qemu/target/sh4/translate.c

Source group: `group-036769-f583fb252ba4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/sh4/Kconfig`
- **Purpose:** Enables SH4 target configuration and wires required interrupt-controller dependency.
- **Important symbols/config:** `config SH4` (bool), `select SH_INTC` explicitly required for `sh_intc_get_pending_vector`.
- **Dependencies:** Build-time dependency on SH interrupt controller support.
- **Integration role:** Minimal architecture gate so SH4 target code can rely on interrupt vector query APIs.
- **Risks:** Silent breakage if `SH_INTC` selection is removed; runtime interrupt delivery path would fail.

## `sources/virtualization-containers/qemu/target/sh4/cpu-param.h`
- **Purpose:** Defines SH4 target address-space/page constants used by common QEMU target code.
- **Important symbols/config:** `TARGET_PAGE_BITS=12` (4 KiB), `TARGET_VIRT_ADDR_SPACE_BITS=31` in user-mode, `32` otherwise.
- **Dependencies:** `CONFIG_USER_ONLY` changes virtual address width assumptions.
- **Integration role:** Feeds MMU/TLB/page helpers and translator page-bound logic.
- **Risks:** Address-width mismatch can cause incorrect sign/overflow behavior in user emulation paths.

## `sources/virtualization-containers/qemu/target/sh4/cpu-qom.h`
- **Purpose:** Declares QOM CPU type names and class/object declarations for SuperH CPUs.
- **Important symbols/config:** `TYPE_SUPERH_CPU`, model types (`sh7750r`, `sh7751r`, `sh7785`), `OBJECT_DECLARE_CPU_TYPE`.
- **Dependencies:** QEMU object model (`hw/core/cpu.h`).
- **Integration role:** Shared naming/type glue used by class registration and CPU model lookup.
- **Risks:** Type-name drift breaks `-cpu` model resolution and object-class discovery.

## `sources/virtualization-containers/qemu/target/sh4/cpu.c`
- **Purpose:** Core SH4 CPU class implementation: reset/realize, TB state plumbing, model registration, TCG ops hookup.
- **Important symbols/config:** `superh_get_tb_cpu_state`, `superh_cpu_synchronize_from_tb`, `sh4_cpu_mmu_index`, `superh_cpu_reset_hold`, `superh_tcg_ops`, per-model init/class init (`sh7750r`, `sh7751r`, `sh7785`).
- **Dependencies:** TCG, softfloat helpers, migration stubs, sysemu CPU ops (system mode), translation entry points from `translate.c`.
- **Integration role:** Central dispatcher between generic CPU loop and SH4-specific execution semantics.
- **Risks:** TB flag composition is delicate (delay slots/FPSCR/SR/gUSA/unalign); reset-time FP status setup must match architectural expectations; system vs user-mode conditionals can diverge behavior.

## `sources/virtualization-containers/qemu/target/sh4/cpu.h`
- **Purpose:** Main SH4 architectural state and ABI header for emulator internals.
- **Important symbols/config:** SR/FPSCR bit definitions, TB flags, `tlb_t`, `CPUSH4State`, CPU feature flags (`SH_FEATURE_SH4A`, `SH_FEATURE_BCR3_AND_BCR4`), MMU/PTE field macros, inline `cpu_read_sr`/`cpu_write_sr`.
- **Dependencies:** QEMU CPU core headers, float status support, QOM type declarations.
- **Integration role:** Shared contract across CPU core, translator, helpers, gdbstub, monitor.
- **Risks:** High coupling: incorrect bit constants or field ordering breaks translation, debug register mapping, exceptions, and MMU behavior; split SR bits (`sr_m/sr_q/sr_t`) must stay consistent with packed SR operations.

## `sources/virtualization-containers/qemu/target/sh4/gdbstub.c`
- **Purpose:** Maps SH4 architectural registers to/from GDB remote protocol register numbers.
- **Important symbols/config:** `superh_cpu_gdb_read_register`, `superh_cpu_gdb_write_register`, banked GPR logic via `SR_MD/SR_RB`, FPR bank logic via `FPSCR_FR`, 59 core regs.
- **Dependencies:** `cpu.h`, `gdbstub/helpers.h`.
- **Integration role:** Debugger interoperability for inspection/modification of CPU state.
- **Risks:** Register-index mapping errors are easy to introduce and hard to detect; banked-register conditions depend on current SR/FPSCR state and can confuse debugging if stale.

## `sources/virtualization-containers/qemu/target/sh4/helper.c`
- **Purpose:** Implements SH4 MMU/TLB translation, exception/interrupt routing, and memory-mapped TLB register behavior.
- **Important symbols/config:** MMU fault codes, `get_physical_address`, `get_mmu_address`, `superh_cpu_tlb_fill`, `superh_cpu_do_interrupt`, TLB replacement/use tracking (`itlb_replacement`, `increment_urc`), mapped ITLB/UTLB read-write helpers.
- **Dependencies:** QEMU TLB/page APIs, logging, plugins; system-mode depends on `sh_intc` and runstate reset request APIs.
- **Integration role:** Runtime memory access authority for TCG load/store and fetch paths; translates hardware-like MMU faults into SH4 exception vectors.
- **Risks:** Exception code mapping and delay-slot interaction are correctness-critical; TLB flush timing on entry overwrite affects memory consistency; privileged-area checks are subtle and mode-dependent.

## `sources/virtualization-containers/qemu/target/sh4/helper.h`
- **Purpose:** Declares TCG helper interfaces used by translated SH4 instructions.
- **Important symbols/config:** Exception helpers (`raise_*`, `sleep`, `trapa`), MMU/cache helpers (`ldtlb`, `movcal`, `ocbi`), arithmetic/FPU helpers (`mac*`, `ld_fpscr`, float ops, vector ops).
- **Dependencies:** Consumed by generated helper info in translator via `exec/helper-info.c.inc`.
- **Integration role:** ABI boundary between translated TCG ops and C helper implementations in `op_helper.c`.
- **Risks:** Signature mismatches between declarations and implementations can produce wrong codegen or runtime crashes.

## `sources/virtualization-containers/qemu/target/sh4/meson.build`
- **Purpose:** Build wiring for SH4 target sources across common/system/user builds.
- **Important symbols/config:** `sh4_ss` (`cpu.c`, `helper.c`, `op_helper.c`, `translate.c`), `sh4_common_system_ss` (`gdbstub.c`, `monitor.c`), `sh4_user_ss` (`gdbstub.c`).
- **Dependencies:** Meson source-set framework and QEMU target registration maps.
- **Integration role:** Ensures proper source inclusion by emulation mode.
- **Risks:** Misclassification of files by mode causes link failures or missing functionality (notably monitor/system-only pieces).

## `sources/virtualization-containers/qemu/target/sh4/monitor.c`
- **Purpose:** HMP monitor command support to display SH4 ITLB/UTLB contents.
- **Important symbols/config:** `hmp_info_tlb`, `print_tlb`, uses `ITLB_SIZE`/`UTLB_SIZE` and `tlb_t` fields.
- **Dependencies:** Monitor APIs, CPU env access.
- **Integration role:** Operational diagnostics for MMU/TLB state during system emulation.
- **Risks:** Read-only diagnostics, but formatting must track struct fields to remain useful.

## `sources/virtualization-containers/qemu/target/sh4/op_helper.c`
- **Purpose:** Implements instruction-level helpers: exceptions, sleep/trap, MOVCA/OCBI behavior, MAC ops, FPSCR updates, and software floating-point instruction semantics.
- **Important symbols/config:** `raise_exception`, `helper_sleep`, `helper_trapa`, `helper_movcal`/`helper_ocbi`, `helper_macl`/`helper_macw`, `helper_ld_fpscr`, `update_fpscr`, full set of float helpers (`fadd/fsub/fmul/fdiv/fcmp/...`).
- **Dependencies:** `cpu.h`, helper-proto, MMU load/store helpers, softfloat library.
- **Integration role:** Semantic backend for translator-emitted helper calls, especially for complex/exceptional ops.
- **Risks:** Floating-point exception flag/cause/enable handling is intricate; MOVCA emulation correctness depends on backup-list lifecycle; saturation arithmetic paths have edge-case overflow behavior.

## `sources/virtualization-containers/qemu/target/sh4/translate.c`
- **Purpose:** SH4 TCG translator: instruction decode, TB generation, control-flow/delay-slot handling, privileged/FPU checks, and user-mode gUSA atomic sequence handling.
- **Important symbols/config:** `DisasContext`, `sh4_translate_init`, `_decode_opc`/`decode_opc`, `gen_save_cpu_state`, delay-slot flags, `decode_gusa`, `sh4_tr_ops`, `sh4_translate_code`.
- **Dependencies:** TCG ops, translator framework, helper declarations (`helper.h`), CPU state definitions.
- **Integration role:** Main execution frontend converting SH4 opcodes into TCG IR consumed by runtime.
- **Risks:** Very high complexity and dense opcode tables; delay-slot and TB flag transitions are fragile; gUSA transformation/fallback paths can affect atomic correctness and plugin interaction; privilege/FPSCR gating bugs can become silent ISA mismatches.

## Study Notes
- SH4 implementation is tightly coordinated across `cpu.h` constants, translator flag logic, and helper exception paths; changes should be validated end-to-end.
- Distinction between `CONFIG_USER_ONLY` and system mode is foundational (address width, MMU behavior, interrupts, monitor support, sysemu ops).
- Delay-slot semantics appear in CPU state sync, interrupt replay, translator control-flow, and exception handling; treat as a cross-cutting correctness axis.
- gUSA handling in user mode is a specialized optimization/atomicity mechanism; failures fall back to exclusive execution, which is safer but performance-sensitive.

