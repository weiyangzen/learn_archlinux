# Research: sources/virtualization-containers/qemu/target/microblaze/insns.decode

Source group: `group-036733-5d703866336a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/microblaze/Kconfig`
- **Purpose:** Enables the MicroBlaze target in QEMU build config.
- **Important config:** `config MICROBLAZE` selects `DEVICE_TREE` (comment says required by `boot.c`).
- **Dependencies:** QEMU Kconfig system; indirect dependency on device-tree support.
- **Integration role:** Build-time feature gate for target inclusion.
- **Risks:** Minimal; wrong `select` would break platform boot glue.
- **Study notes:** Track where `CONFIG_MICROBLAZE` and `DEVICE_TREE` are consumed in target/board init paths.

## `sources/virtualization-containers/qemu/target/microblaze/cpu-param.h`
- **Purpose:** Defines target-wide architectural parameters.
- **Important symbols/config:**
  - `TARGET_VIRT_ADDR_SPACE_BITS` = 32 in `CONFIG_USER_ONLY`, else 64.
  - `TARGET_PAGE_BITS` fixed to 12 (4 KiB), with FIXME about hardware supporting smaller pages.
- **Dependencies:** `CONFIG_USER_ONLY`; QEMU target memory/page abstractions.
- **Integration role:** Affects address-space and page-size assumptions across TCG/MMU code.
- **Risks:** 4 KiB hardcode may diverge from real MicroBlaze configs (1 KiB possible).
- **Study notes:** Cross-check with MMU/TLB page-size handling in `mmu.c`.

## `sources/virtualization-containers/qemu/target/microblaze/cpu-qom.h`
- **Purpose:** QOM type declaration for MicroBlaze CPU object.
- **Important symbols/config:** `TYPE_MICROBLAZE_CPU`, `OBJECT_DECLARE_CPU_TYPE(...)`.
- **Dependencies:** `hw/core/cpu.h` and QOM macros.
- **Integration role:** Type identity and class/object casting used by CPU init/realize/reset flows.
- **Risks:** Type-name mismatch would break object lookup/instantiation.
- **Study notes:** Follow usage in `cpu.c` (`type_register_static`, class init).

## `sources/virtualization-containers/qemu/target/microblaze/cpu.c`
- **Purpose:** Core CPU object lifecycle, runtime ops wiring, and feature/PVR configuration.
- **Important symbols/config:**
  - `mb_cpu_lookup[]` + `DEFAULT_CPU_VERSION` map version strings to PVR0 MBV code.
  - PC/state hooks: `mb_cpu_set_pc`, `mb_get_tb_cpu_state`, `mb_cpu_synchronize_from_tb`, `mb_restore_state_to_opc`.
  - MMU mode selector: `mb_cpu_mmu_index`.
  - Realize-time property validation and PVR register synthesis in `mb_cpu_realizefn`.
  - QOM class wiring in `mb_cpu_class_init`; TCG ops table `mb_tcg_ops`.
- **Dependencies:** QEMU CPU/QOM/device frameworks, TCG CPU ops, gdbstub registration, softfloat init, system-only IRQ/MMU helpers.
- **Integration role:** Central glue between architectural state (`cpu.h`), translation (`translate.c`), exceptions/MMU (`helper.c`/`mmu.c`), migration (`machine.c`), and debugger (`gdbstub.c`).
- **Risks:**
  - Invalid `version` only logs, may leave inconsistent guest expectations.
  - Many behavior switches tied to `cfg.*`; mis-set properties can silently change ISA/exception behavior.
  - Security/non-secure AXI signals only exist system-side; user/system divergence can hide bugs.
- **Study notes:** Start from `mb_cpu_class_init` to map execution callbacks, then inspect `mb_cpu_realizefn` for feature model semantics.

## `sources/virtualization-containers/qemu/target/microblaze/cpu.h`
- **Purpose:** Main architectural header: CPU state, config struct, constants, and external interfaces.
- **Important symbols/config:**
  - Exception IDs (`EXCP_*`), MSR/ESR/FSR bit definitions, PVR masks, non-secure masks.
  - `CPUMBState` fields and TB flags (`IMM_FLAG`, `D_FLAG`, `MSR_TB_MASK`, etc.).
  - `MicroBlazeCPUConfig` property-backed feature model.
  - Inline MSR accessors: `mb_cpu_read_msr`/`mb_cpu_write_msr` split carry handling (`msr_c`).
- **Dependencies:** QEMU CPU common/interrupt/floating support; MMU type under `!CONFIG_USER_ONLY`.
- **Integration role:** Contract shared by runtime, translator, helpers, MMU, gdb, and migration.
- **Risks:**
  - Dual representation of MSR carry (`msr` + `msr_c`) is subtle; serialization and translator must stay consistent.
  - TB flags must not overlap with MSR bits (`QEMU_BUILD_BUG_ON` protects this).
- **Study notes:** Understand `end_reset_fields` boundary: reset clears only prefix of state.

## `sources/virtualization-containers/qemu/target/microblaze/gdbstub.c`
- **Purpose:** GDB register read/write implementation for MicroBlaze.
- **Important symbols/config:**
  - GDB register index mapping (`GDB_PC`, `GDB_MSR`, `GDB_PVR0..GDB_PVR11`, etc.).
  - Stack protector coprocessor register handlers (`GDB_SP_SHL`, `GDB_SP_SHR`).
- **Dependencies:** `cpu.h`, `gdbstub/helpers.h`, CPU config PVR array.
- **Integration role:** Debugger visibility/control for general regs, special regs, and stack-protection state.
- **Risks:** Non-modeled regs return zero; tooling expecting full hardware model may misinterpret state.
- **Study notes:** Compare mapping comment vs implementation to verify skipped/placeholder registers.

## `sources/virtualization-containers/qemu/target/microblaze/helper.c`
- **Purpose:** Runtime exception/MMU interrupt-path helpers (mostly system emulation paths).
- **Important symbols/config:**
  - Unaligned access path: `mb_unaligned_access_internal`, ESR composition with `ESR_ESS_FLAG`.
  - TLB fill path: `mb_cpu_tlb_fill` (nommu fast path, MMU lookup, miss/prot exception setup).
  - Exception dispatcher: `mb_cpu_do_interrupt` handles `EXCP_HW_EXCP/MMU/IRQ/HW_BREAK`.
  - IRQ acceptance gate: `mb_cpu_exec_interrupt`.
- **Dependencies:** CPU/MMU APIs, cputlb, plugin callbacks, logging, CPU loop exit helpers.
- **Integration role:** Connects translator/runtime memory faults and interrupt signals to architectural exception semantics.
- **Risks:**
  - Exception-state correctness depends on precise `iflags` invariants.
  - Recursive fault handling aborts (`cpu_abort`) for EXCP_MMU reentry.
- **Study notes:** Follow how `env->regs[14/16/17]`, `msr` save/restore bits, and vector offsets encode trap/return protocol.

## `sources/virtualization-containers/qemu/target/microblaze/helper.h`
- **Purpose:** Declares TCG helper signatures used by generated translation code.
- **Important symbols/config:** Arithmetic/FPU helpers, stream helpers, stack protection, MMU and EA load/store helpers (system-only).
- **Dependencies:** TCG helper declaration macros and `CONFIG_USER_ONLY` gating.
- **Integration role:** ABI boundary between `translate.c` generated calls and C helper implementations (`op_helper.c`, `helper.c`).
- **Risks:** Signature mismatch between declarations and implementations can cause hard-to-debug runtime faults.
- **Study notes:** Use this as checklist when auditing helper coverage in translator decode paths.

## `sources/virtualization-containers/qemu/target/microblaze/insns.decode`
- **Purpose:** Decodetree specification for MicroBlaze instruction encodings and operand extraction.
- **Important symbols/config:**
  - Operand formats (`@typea`, `@typeb`, etc.) and immediate extension `%extimm` via `typeb_imm`.
  - Full opcode table including delay-slot branches, privilege ops, MMU ops, FPU ops, and EA variants.
  - `wdic` entries explicitly modeled as cache-op no-ops in QEMU.
- **Dependencies:** QEMU decodetree generator; `translate.c` `decode-insns.c.inc`.
- **Integration role:** Source-of-truth for decode; drives which `trans_*` handlers must exist.
- **Risks:** Decode/translate drift causes silent misexecution; overlapping patterns need careful ordering.
- **Study notes:** Map tricky pseudo-types (`typea0`, `typeb_bs`, `typeb_ie`) to handler assumptions in `translate.c`.

## `sources/virtualization-containers/qemu/target/microblaze/machine.c`
- **Purpose:** VM migration state description for MicroBlaze CPU/MMU.
- **Important symbols/config:**
  - `vmstate_mmu`, `vmstate_env`, `vmstate_mb_cpu`.
  - Custom `vmstate_msr` get/put preserves synthesized MSR carry behavior through accessor helpers.
- **Dependencies:** QEMU migration/vmstate framework; `cpu.h` and MMU structures.
- **Integration role:** Ensures live migration/save-restore consistency for architectural and MMU state.
- **Risks:** Versioning is minimal; future state-layout changes need careful compatibility management.
- **Study notes:** Verify reset-persistent fields vs migrated fields alignment (all relevant runtime fields appear serialized).

## `sources/virtualization-containers/qemu/target/microblaze/meson.build`
- **Purpose:** Build wiring for MicroBlaze target sources.
- **Important symbols/config:**
  - `decodetree.process('insns.decode')`.
  - Shared/common/user/system source-set composition.
  - Registration into `target_user_arch`, `target_system_arch`, `target_common_system_arch`.
- **Dependencies:** Meson source-set infra; decodetree generator.
- **Integration role:** Controls which files compile for linux-user vs system emulation.
- **Risks:** Wrong source-set placement can break one emulation mode only.
- **Study notes:** System-only files: `mmu.c`, `machine.c`; common core includes translator/helpers.

## `sources/virtualization-containers/qemu/target/microblaze/mmu.c`
- **Purpose:** MicroBlaze software MMU/TLB model and special MMU register behavior.
- **Important symbols/config:**
  - TLB page-size decode and per-entry flush (`tlb_decode_size`, `mmu_flush_idx`).
  - Address translation with zone permissions and PID matching (`mmu_translate`).
  - MMU register emulation (`mmu_read`, `mmu_write`) including TLB RAM access and TLBSX lookup.
- **Dependencies:** `mmu.h` structures/masks, CPU config (`cfg.mmu*`, `addr_mask`), QEMU TLB flush/set APIs.
- **Integration role:** Backing for helper-level MMU accesses and runtime TLB fill in `helper.c`.
- **Risks:**
  - Unsupported sub-4K pages abort QEMU (`abort()`), despite hardware variability.
  - Some invalid operations only log guest errors; guest may continue with degraded semantics.
- **Study notes:** Pay attention to zone override logic (`ZPR`) and mmu mode (`cfg.mmu == 1` disables zones).

## `sources/virtualization-containers/qemu/target/microblaze/mmu.h`
- **Purpose:** MMU constants, data structures, and function prototypes.
- **Important symbols/config:**
  - MMU special register IDs (`MMU_R_*`), TLB field masks (`TLB_*`), `TLB_ENTRIES=64`.
  - `MicroBlazeMMU` layout (tag/data rams + TIDs + control regs).
  - `MicroBlazeMMULookup` result contract with `ERR_PROT/ERR_MISS/ERR_HIT`.
- **Dependencies:** `cpu.h` types and QEMU macros.
- **Integration role:** Shared API between translator/helpers/runtime MMU logic.
- **Risks:** Data-width assumptions (32-bit paddr/vaddr in lookup) rely on higher-level masking rules.
- **Study notes:** Cross-reference mask semantics with `mmu_translate` implementations for permission behavior.

## `sources/virtualization-containers/qemu/target/microblaze/op_helper.c`
- **Purpose:** Instruction semantic helpers not directly emitted as pure TCG ops (exceptions, FPU, division, streams, EA memory ops, MMU reg ops).
- **Important symbols/config:**
  - Division corner cases with optional exception raising (`raise_divzero`, `helper_divs/divu`).
  - FPU ops + exception flag propagation to `FSR` and optional trap (`update_fpu_flags`).
  - Stack protection trap helper (`helper_stackprot`).
  - System-only EA loads/stores and transaction-failed path (`mb_transaction_failed_internal`).
- **Dependencies:** Softfloat, CPU loop-exit/GETPC helpers, MMU APIs, address-space accessors.
- **Integration role:** Called from `translate.c` via `helper.h` declarations for complex/privileged semantics.
- **Risks:**
  - Stream get/put is unimplemented behavior (logs + synthetic values), can break guest software expecting real devices.
  - Exception behavior depends on config bits (`div_zero_exception`, bus-exception enables, PVR2 flags).
- **Study notes:** Audit helper side effects on `env->msr/esr/fsr/ear` to verify architectural fidelity.

## `sources/virtualization-containers/qemu/target/microblaze/translate.c`
- **Purpose:** Main TCG translator for MicroBlaze instructions, including decode dispatch, TB flag/state management, branch-delay semantics, and memory ops.
- **Important symbols/config:**
  - `DisasContext` tracks `tb_flags`, `ext_imm`, `mem_index`, jump condition/destination.
  - Extensive `trans_*` handlers generated/paired with `insns.decode`.
  - Delay-slot and return-from-exception machinery (`D_FLAG`, `DRTI/DRTB/DRTE`).
  - Memory addressing helpers for normal and EA accesses; optional alignment exception encoding.
  - TB finalization logic in `mb_tr_tb_stop` for direct/indirect branch exits.
- **Dependencies:** TCG core, translator framework, generated decode include, helper calls, CPU flag conventions from `cpu.h`.
- **Integration role:** Defines execution semantics for virtually all guest instructions; central performance/correctness path.
- **Risks:**
  - Delay-slot/iflags interactions are subtle and high-risk for control-flow bugs.
  - Some architecturally invalid states only log or abort (`unaligned PC` abort comment notes TODO).
  - Behavior is heavily feature-gated by `cfg` fields; mismatch with PVR/config can desync guest expectations.
- **Study notes:** Best reading order: translation loop lifecycle (`mb_tr_*`) → control-flow ops → load/store paths → privileged/MMU ops → helper-backed operations.

