# Research: sources/virtualization-containers/qemu/hw/intc/pnv_xive2_regs.h

Source group: `group-036263-4847056d2dc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/intc/pnv_xive2.c`

- **Purpose**
  - POWER10 PowerNV XIVE2 interrupt controller model: routing/presentation logic, MMIO/XSCOM register behavior, VST table access, and QOM device lifecycle (`realize`, `reset`, type registration).
- **Important symbols/config**
  - VST metadata and addressing: `vst_infos[]`, `pnv_xive2_vst_addr*`, `pnv_xive2_vst_read/write`, VSD mode handling (exclusive/forward/indirect).
  - Engine/watch flows: `pnv_xive2_end*_watch_*`, `pnv_xive2_nxc_*` for END/NxC cache watch assign/load/update.
  - MMIO regions and ops: CQ/VC/PC/TCTXT/notify/sync/LSI/TM indirect (`pnv_xive2_ic_*_ops`), plus `pnv_xive2_xscom_ops`.
  - Presenter/router/notifier hooks: class wiring in `pnv_xive2_class_init` (`get_eas/get_end/get_nvp/get_nvgc`, `notify`, `match_nvt`, `broadcast`).
  - FW-visible defaults: `PNV_XIVE2_CAPABILITIES`, `PNV_XIVE2_CONFIGURATION`; BAR setup via CQ writes.
- **Dependencies**
  - Heavily depends on QEMU PPC/PowerNV stack: `pnv_chip`, `xive2` core/presenter/router APIs, DMA/address_space APIs, memory regions, CPU PIR helpers, FDT node emit.
  - Register definitions from `xive*_regs.h` and local `pnv_xive2_regs.h`.
- **Integration role**
  - Central XIVE2 device for PowerNV machine/chip model; bridges firmware table programming to interrupt delivery and thread-context (TIMA) interactions.
  - Exposes XSCOM config path and runtime MMIO surfaces used by guest firmware/OS.
- **Risks**
  - Many “not modeled” paths (ESB/EAS cache details, LSI, queue overflow backing behavior) can diverge from hardware semantics.
  - Remote VST forwarding scans all chips (`pnv_xive2_get_remote`), correctness depends on BAR/VSD consistency.
  - Several `assert()`-based assumptions (watch engines, notify writes) can hard-fail on malformed guest behavior.
  - Complex page-size/compression/indirect-table logic is error-prone for migration/debug.
- **Study notes**
  - Read in this order: VST addressing -> CQ BAR programming -> VC/PC watch engines -> presenter matching/broadcast -> TM direct/indirect path.
  - Track bitfield sources in `pnv_xive2_regs.h` while following register handlers.

## `sources/virtualization-containers/qemu/hw/intc/pnv_xive2_regs.h`

- **Purpose**
  - Register map/bitfield constants for POWER10 XIVE2 CQ/VC/PC/TCTXT engines and VSD table semantics.
- **Important symbols/config**
  - CQ capability/config/BAR/TAR/TDR/FIR fields (`CQ_XIVE_CAP`, `CQ_XIVE_CFG`, `CQ_*_BAR`, `CQ_TAR`, `CQ_TDR`).
  - VC cache/sync/watch fields (`VC_*_FLUSH_*`, `VC_ENDC_*`, watch specs/data).
  - PC NxC fields (`PC_NXC_*`, table compression, watch spec/data).
  - VST IDs (`VST_ESB...VST_ERQ`) and VSD mode/address/page bits (`VSD_MODE`, `VSD_INDIRECT`, `VSD_TSIZE`).
- **Dependencies**
  - Uses PPC bit macros (`PPC_BIT`, `PPC_BITMASK`) and is consumed primarily by `pnv_xive2.c`.
- **Integration role**
  - Single source of numeric contract between modeled registers and firmware/software expectations.
- **Risks**
  - Subtle typo/offset mismatch here propagates into silent behavioral bugs in MMIO/XSCOM handlers.
- **Study notes**
  - Keep this header open when tracing read/write handlers; most logic is direct bit extraction/set.

## `sources/virtualization-containers/qemu/hw/intc/pnv_xive_regs.h`

- **Purpose**
  - Older (pre-XIVE2) PowerNV XIVE register definitions retained for legacy controller model compatibility.
- **Important symbols/config**
  - CQ/PC/VC offset macros, legacy VSD semantics, scrub/cache/watch fields, and VC queue config bits.
- **Dependencies**
  - PPC bit macros; consumed by older PowerNV XIVE model files.
- **Integration role**
  - Coexists with XIVE2 headers; helps maintain parallel support for older POWER generations.
- **Risks**
  - Similar names to XIVE2 constants can cause confusion/misuse if includes are mixed carelessly.
- **Study notes**
  - Compare `VSD_ADDRESS_MASK`/table selectors with XIVE2 to understand generation differences.

## `sources/virtualization-containers/qemu/hw/intc/ppc-uic.c`

- **Purpose**
  - PPC4xx Universal Interrupt Controller (UIC) DCR-based model with normal/critical IRQ outputs.
- **Important symbols/config**
  - DCR register map (`DCR_UIC*`), edge/level and critical split logic in `ppcuic_set_irq` + `ppcuic_trigger_irq`.
  - Optional vector mode (`use_vectors` property) and vector generation (`uicvcr/uicvr`).
  - Migration state via `ppc_uic_vmstate`.
- **Dependencies**
  - PPC4xx DCR framework, SysBus IRQ/GPIO plumbing, VMState migration.
- **Integration role**
  - Acts as SoC interrupt concentrator for PPC4xx machine models.
- **Risks**
  - Priority/vector semantics are compact and easy to regress; edge-vs-level handling must match guest assumptions.
- **Study notes**
  - Key behavior is in three functions: `ppcuic_set_irq`, `ppcuic_trigger_irq`, `dcr_write_uic`.

## `sources/virtualization-containers/qemu/hw/intc/realview_gic.c`

- **Purpose**
  - Thin wrapper around ARM GIC for RealView boards with board-specific MMIO layout and fixed IRQ count.
- **Important symbols/config**
  - Hardcoded `numirq = 96`, pass-through inbound/outbound IRQ wiring.
  - Container region mapping distributor/CPU interfaces at RealView offsets.
- **Dependencies**
  - `TYPE_ARM_GIC`, SysBus MMIO/IRQ helpers.
- **Integration role**
  - Board glue: adapts generic ARM GIC device to RealView memory map and GPIO shape.
- **Risks**
  - Minimal logic; main risk is wrong mapping offsets or IRQ line count mismatch.
- **Study notes**
  - Review `realview_gic_realize` and `realview_gic_init` only; file is intentionally small.

## `sources/virtualization-containers/qemu/hw/intc/riscv_aclint.c`

- **Purpose**
  - RISC-V ACLINT implementation: MTIMER (`mtime/mtimecmp`) and software interrupt blocks (MSWI/SSWI).
- **Important symbols/config**
  - Timer core: `riscv_aclint_mtimer_write_timecmp`, RTC conversion helpers, per-hart `QEMUTimer`.
  - MMIO handlers for timer and SWI; sparse hart handling via `cpu_by_arch_id`.
  - Device constructors: `riscv_aclint_mtimer_create`, `riscv_aclint_swi_create`.
  - Reset/migration handling (`time_delta`, `timecmp[]`, timer arrays).
- **Dependencies**
  - RISC-V CPU interrupt claiming, timer helpers (`riscv_timer_write_timecmp`), SysBus/MMIO/VMState.
- **Integration role**
  - Provides local timer/software interrupts expected by RISC-V platforms/firmware.
- **Risks**
  - Time conversion overflow paths and 32-bit split writes are delicate.
  - Sparse harts are tolerated; callers must still configure matching hart ranges.
- **Study notes**
  - Follow write path first (`mtimecmp` and `mtime` writes) because it drives both interrupt timing and virtual time offset semantics.

## `sources/virtualization-containers/qemu/hw/intc/riscv_aplic.c`

- **Purpose**
  - RISC-V APLIC model for AIA: source config, pending/enabled state, wired delivery (IDC) or MSI delivery.
- **Important symbols/config**
  - Register map constants (`APLIC_DOMAINCFG`, `SOURCECFG`, `SETIP/CLRIP/SETIE/CLRIE`, `TARGET`, `IDC_*`).
  - Core state transitions: `riscv_aplic_request`, `riscv_aplic_set_pending/enabled*`, rectified level/edge input handling.
  - Delivery paths: `riscv_aplic_msi_send` and IDC arbitration (`riscv_aplic_idc_topi/claimi/update`).
  - KVM split logic (`riscv_use_emulated_aplic`, KVM AIA MSI checks).
- **Dependencies**
  - RISC-V CPU IRQ claiming, MSI write to system memory, KVM helpers, migration state arrays.
- **Integration role**
  - Platform interrupt controller feeding IMSIC (MSI mode) or external interrupt lines (wired mode), with parent/child domain delegation.
- **Risks**
  - Spec-heavy behavior: source modes, delegation, and level re-pend rules can be subtle.
  - KVM/emulation split introduces dual-path maintenance risk.
- **Study notes**
  - Read control flow as: MMIO write -> state mutation -> per-irq/per-idc update; verify `msimode` branches at each stage.

## `sources/virtualization-containers/qemu/hw/intc/riscv_imsic.c`

- **Purpose**
  - RISC-V IMSIC model for incoming MSIs and AIA interrupt-file CSR-backed behavior.
- **Important symbols/config**
  - Per-page pending/enabled state arrays (`eistate`), delivery/threshold (`eidelivery`, `eithreshold`), `topei` selection.
  - CSR RMW callback path (`riscv_imsic_rmw`) for EIP/EIE/EIDELIVERY/EITHRESHOLD/TOPEI access.
  - MMIO MSI injection writes (`IMSIC_MMIO_PAGE_LE`) and optional KVM MSI forwarding.
- **Dependencies**
  - RISC-V CPU AIA hooks (`riscv_cpu_set_aia_ireg_rmw_fn`, GEILEN), interrupt claiming, KVM irqchip checks, VMState.
- **Integration role**
  - Endpoint local interrupt-file per hart (and guest pages), usually paired with APLIC MSI delivery.
- **Risks**
  - Concurrency-sensitive update pattern uses atomics; ordering bugs can affect interrupt line correctness.
  - Different behavior with/without in-kernel irqchip changes migration/state ownership.
- **Study notes**
  - Focus on `riscv_imsic_update` race-avoidance comment and `riscv_imsic_rmw` privilege/page decode.

## `sources/virtualization-containers/qemu/hw/intc/rx_icu.c`

- **Purpose**
  - Renesas RX ICUa interrupt controller model with configurable trigger sense and priority-based arbitration.
- **Important symbols/config**
  - Registerfield-generated offsets/bitfields (`IR`, `IER`, `IPR`, `FIR`, `IRQCR`, NMI regs).
  - IRQ ingestion and edge/level detection in `rxicu_set_irq`.
  - Arbitration/ack flow: `rxicu_request`, `rxicu_ack_irq`, FIR-vectored vs normal output selection.
  - Properties: `ipr-map`, `trigger-level`.
- **Dependencies**
  - QEMU registerfields helpers, SysBus MMIO/IRQ, VMState.
- **Integration role**
  - SoC-local interrupt concentrator and priority resolver for RX machine models.
- **Risks**
  - Correctness depends on board-provided `ipr-map` and trigger-level configuration.
  - Some features are explicitly unimplemented (DTC/DMAC/NMI details), limiting fidelity.
- **Study notes**
  - Verify sense mode transitions and request clearing, especially for level-triggered lines.

## `sources/virtualization-containers/qemu/hw/intc/s390_flic.c`

- **Purpose**
  - QEMU-emulated s390 floating interrupt controller (common + qemu backend), including service, I/O, machine-check, and AIS mode handling.
- **Important symbols/config**
  - Global access helpers (`s390_get_flic*`), runtime backend selection in `s390_flic_init`.
  - Pending queues and dispatch: `qemu_s390_inject_service/io/crw_mchk`, dequeue helpers, notification to CPUs.
  - AIS suppression mode logic (`simm/nimm`, `modify_ais_mode`, `inject_airq`).
  - Migration: base + optional full-state subsection with IO queue lists and AIS fields.
- **Dependencies**
  - s390 CPU/CSS subsystems, SysBus/QOM, migration VMState, BQL assumptions.
- **Integration role**
  - Central interrupt broker for non-KVM s390x guests; also defines common type/class interface used by KVM backend.
- **Risks**
  - Queue/state consistency relies on BQL and careful pending-bit maintenance.
  - Static cached pointers assume single FLIC instance.
- **Study notes**
  - Separate “common interface methods” from “QEMU backend behavior” when reading class init.

## `sources/virtualization-containers/qemu/hw/intc/s390_flic_kvm.c`

- **Purpose**
  - KVM-backed s390 FLIC implementation with ioctl-based injection, AIS control, adapter routing, and migration of pending IRQs/AIS state.
- **Important symbols/config**
  - Kernel device interactions: `KVM_CREATE_DEVICE`, `KVM_DEV_FLIC_*` attrs, enqueue/get-all/clear/reset paths.
  - Injection wrappers (`kvm_s390_inject_*`) with fallback to legacy ioctl if enqueue not supported.
  - Adapter route management through KVM GSI routing APIs.
  - Migration hooks (`kvm_flic_save/load`, AIS pre-save/post-load tmp subsection).
- **Dependencies**
  - KVM s390 APIs, adapter/CSS helpers, migration framework, object/class inheritance from `TYPE_S390_FLIC_COMMON`.
- **Integration role**
  - Hardware-accelerated counterpart to `s390_flic.c`; overrides common class methods for host-kernel offload.
- **Risks**
  - Extensive ioctl error paths and feature probing (`clear_io_supported`, AIS availability) can cause host-dependent behavior differences.
  - Migration compatibility sensitive to kernel capabilities and guest CPU feature alignment.
- **Study notes**
  - Trace lifecycle: realize (create fd + probe attrs) -> runtime inject/map ops -> reset -> migration save/load.

