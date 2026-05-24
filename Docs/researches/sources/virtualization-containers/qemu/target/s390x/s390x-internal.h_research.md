# Research: sources/virtualization-containers/qemu/target/s390x/s390x-internal.h

Source group: `group-036764-44352c466326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/s390x/interrupt.c`
- **Purpose:** Central S/390 interrupt injection and pending-interrupt detection for system emulation (`!CONFIG_USER_ONLY`), with backend split between KVM and TCG.
- **Important symbols/config:** `trigger_pgm_exception`, `s390_program_interrupt`, `cpu_inject_*`, `s390_cpu_has_*_int`, `INTERRUPT_*` flags, PSW masks (`PSW_MASK_EXT/IO/MCHECK`), CR gating bits (`CR0_*`, `CR14_*`).
- **Dependencies:** KVM hooks (`kvm_s390_*`), TCG hooks (`tcg_s390_*`), FLIC interfaces (`s390_get_flic`, `qemu_s390_flic_has_*`), generic CPU interrupt API (`cpu_interrupt`).
- **Integration role:** Bridges instruction/MMU/device paths to interrupt delivery and lets the execution loop decide whether an interrupt is currently deliverable.
- **Risks/quirks:** `s390_cpu_has_ext_int()` repeats the external-call check block twice; likely harmless but suspicious maintenance hazard. Correctness depends on pending bit discipline and CR/PSW masking.
- **Study notes:** Track which interrupts are per-vCPU (`env->pending_int`) vs floating (FLIC queues) and where each is consumed/cleared.

## `sources/virtualization-containers/qemu/target/s390x/ioinst.c`
- **Purpose:** Implements S/390 channel-subsystem I/O instructions (XSCH/CSCH/HSCH/MSCH/SSCH/STCRW/STSCH/TSCH/CHSC/SCHM/RSCH/RCHP/SAL).
- **Important symbols/config:** `ioinst_disassemble_sch_ident`, `get_address_from_regs`, validation helpers (`ioinst_schib_valid`, `ioinst_orb_valid`), CHSC command handlers (`SCSC`, `SCPD`, `SDA`, `SEI`), condition-code setting via `setcc`.
- **Dependencies:** CSS/subchannel core (`css_*`), AP and zPCI bridges for CHSC SEI events, PV memory path (`s390_cpu_pv_mem_*`), virtual-memory access helpers (`s390_cpu_virt_mem_*`), interrupt injection (`s390_program_interrupt`).
- **Integration role:** Instruction-level frontend translating architected I/O operations into CSS/FLIC/PV actions, including strict exception-priority behavior (operand/specification/access ordering).
- **Risks/quirks:** Many architecture-specific bitfield checks; easy to regress reserved-bit and alignment behavior. CHSC request/response sharing one page buffer relies on length sanity and page alignment.
- **Study notes:** Focus on exception precedence comments (notably STSCH/TSCH/STCRW) and PV-vs-non-PV branches; these define guest-visible behavior.

## `sources/virtualization-containers/qemu/target/s390x/machine.c`
- **Purpose:** Defines migratable VM state for `S390CPU`, including optional subsections by CPU feature.
- **Important symbols/config:** `vmstate_s390_cpu` (version `4`, minimum `3`), hooks `cpu_pre_save`/`cpu_post_load`, subsections `vmstate_fpu/vregs/riccb/exval/gscb/bpbc/etoken/diag318`.
- **Dependencies:** Migration framework (`VMSTATE_*`), KVM interrupt state save/restore helpers, TCG TOD timer rearming (`tcg_s390_tod_updated`), feature probing (`s390_has_feat`).
- **Integration role:** Serialization contract for live migration/savevm; keeps CPU architectural state and irq blob consistent across source/target and KVM/TCG.
- **Risks/quirks:** Any field ordering/version mistake breaks compatibility. Conditional subsections must match feature negotiation on both ends.
- **Study notes:** Review vmstate version history and `irqstate` buffer handling when auditing migration bugs.

## `sources/virtualization-containers/qemu/target/s390x/meson.build`
- **Purpose:** Build graph for target/s390x sources across common/system/user partitions.
- **Important symbols/config:** source sets (`s390x_ss`, `s390x_system_ss`, etc.), generated header target `gen-features.h`, registration into `target_arch` / `target_system_arch` / `target_common_system_arch` / `target_user_arch`.
- **Dependencies:** Meson `source_set`, native generator executable `gen-features`.
- **Integration role:** Controls which files compile for user-mode vs system-mode and ensures generated CPU feature header is available where needed.
- **Risks/quirks:** Misplacing files between source sets can create link-time or config-specific runtime gaps (especially `CONFIG_USER_ONLY` splits).
- **Study notes:** When adding s390x files, confirm correct source-set placement and whether generated headers are required.

## `sources/virtualization-containers/qemu/target/s390x/mmu_helper.c`
- **Purpose:** S/390 address translation and guest memory access helpers, including DAT walk, low-address protection, storage keys, PV/KVM paths.
- **Important symbols/config:** `mmu_translate`, `mmu_translate_real`, `mmu_translate_asce`, `mmu_real2abs`, `s390_cpu_virt_mem_rw`, `s390_cpu_pv_mem_rw`, exception helper `trigger_access_exception`.
- **Dependencies:** Address-space APIs, page/permission flags, KVM mem-op interfaces, storage-key device (`S390SKeys`), CPU control regs and feature bits (EDAT/IEP/private-space).
- **Integration role:** Backend for TLB fill/memory helpers and I/O instruction memory accesses; enforces architecture exception codes (`PGM_*`) and TEC composition.
- **Risks/quirks:** Subtle correctness surface: ASCE table-type checks, FC large-frame handling, low-address protection semantics, skey races (explicit TODO), and differing KVM vs TCG behavior.
- **Study notes:** Follow translation stages (ASCE type -> region/segment/page entries) and where write/exec permissions are stripped, then mapped to protection exceptions.

## `sources/virtualization-containers/qemu/target/s390x/s390x-internal.h`
- **Purpose:** Internal ABI header for s390x target: lowcore layout, helper inlines, enums, and cross-file function declarations.
- **Important symbols/config:** packed `LowCore` struct with strict offsets/size assert (8192), `get_ilen`, `get_per_atmid`, `wrap_address`, `enum cc_op`, `decode_basedisp_s`, numerous subsystem prototypes.
- **Dependencies:** CPU types/PSW defs, hwaddr/vaddr APIs, softfloat, compile-time config guards.
- **Integration role:** Shared contract tying together translation, interrupts, SIGP, MMU, and device-facing helpers; lowcore offsets are used directly by runtime code.
- **Risks/quirks:** Any struct offset drift or prototype mismatch can cause architecture-visible corruption. Heavy `#ifndef CONFIG_USER_ONLY` split requires careful mode-specific edits.
- **Study notes:** Treat as canonical map for lowcore fields and helper signatures; verify against PoP when changing architectural state layout.

## `sources/virtualization-containers/qemu/target/s390x/sigp.c`
- **Purpose:** Implements SIGP inter-CPU control orders (sense/start/stop/restart/reset/prefix/store-status/emergency/etc.) with condition-code/status reporting.
- **Important symbols/config:** global `qemu_sigp_mutex`, `SigpInfo`, handlers `sigp_*`, save-area structs (`SigpSaveArea`, `SigpAdtlSaveArea`), `handle_sigp`, `do_stop_interrupt`.
- **Dependencies:** CPU state machine (`s390_cpu_get/set_state`), interrupt injectors (`cpu_inject_*`), run-on-target-CPU execution (`run_on_cpu`), memory mapping for status stores, feature checks (VECTOR/GS), PV checks.
- **Integration role:** Orchestrates SMP control flow and guest-observable SIGP semantics; coordinates with stop/restart interrupt paths and system shutdown behavior.
- **Risks/quirks:** Concurrency/race sensitivity (some sensing intentionally racy per architecture). Busy/order serialization via `sigp_order` + global mutex is critical. Store-status memory faults map to SIGP status, not program interrupts.
- **Study notes:** Map each order to either immediate local action or `run_on_cpu` callback; track where CC vs status-word is used.

## `sources/virtualization-containers/qemu/target/s390x/trace-events`
- **Purpose:** Declares s390x tracepoints used by ioinst/cpu-system/sigp paths.
- **Important symbols/config:** `ioinst*`, `cpu_set_state/cpu_halt/cpu_unhalt`, `sigp_finished`.
- **Dependencies:** QEMU tracing infrastructure and generated target trace headers.
- **Integration role:** Lightweight observability for instruction flow, CPU lifecycle transitions, and SIGP completion outcomes.
- **Risks/quirks:** Format/argument mismatch with call sites can break tracing build/runtime diagnostics.
- **Study notes:** Useful first-stop when debugging channel instruction sequencing or SIGP CC results.

## `sources/virtualization-containers/qemu/target/s390x/trace.h`
- **Purpose:** Thin include wrapper for generated s390x trace declarations.
- **Important symbols/config:** `#include "trace/trace-target_s390x.h"`.
- **Dependencies:** Build-time trace code generation.
- **Integration role:** Single include point used by s390x C files to access trace macros.
- **Risks/quirks:** If tracing generation target names change, this include path becomes a hard failure.
- **Study notes:** Minimal file; value is in keeping include conventions consistent across target sources.

