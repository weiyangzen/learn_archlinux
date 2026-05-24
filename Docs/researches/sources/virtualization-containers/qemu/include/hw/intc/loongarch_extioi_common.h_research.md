# Research: sources/virtualization-containers/qemu/include/hw/intc/loongarch_extioi_common.h

Source group: `group-036391-49910f43bb72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/intc/allwinner-a10-pic.h`
- **Purpose:** Declares QOM/sysbus model state for Allwinner A10 PIC.
- **Important symbols/config:** `TYPE_AW_A10_PIC`; register offsets (`VECTOR`, `BASE_ADDR`, `PROTECT`, `NMI`, `*_PENDING`, `SELECT`, `ENABLE`, `MASK`); `AW_A10_PIC_INT_NR=95`; bank count via `DIV_ROUND_UP(...,32)`.
- **Dependencies/integration:** Uses `SysBusDevice`, `MemoryRegion`, and upstream `parent_irq/parent_fiq`; meant to be MMIO interrupt concentrator in SoC wiring.
- **Risks/study notes:** Priority handling is explicitly TODO (`/*priority setting here*/`); correctness depends on matching banked-array semantics for 95 IRQ lines.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gic.h`
- **Purpose:** Public QEMU-facing wrapper for ARM GIC (v1/v2/11MPCore variants).
- **Important symbols/config:** QOM type `TYPE_ARM_GIC`; class `ARMGICClass` extends `ARMGICCommonClass`; documented properties (`num-cpu`, `num-irq`, `revision`, security/virt flags, `first-cpu-index`) and GPIO/MMIO/IRQ layout.
- **Dependencies/integration:** Depends on `arm_gic_common.h`; integration contract is mostly in the long interface comment for boards/machines.
- **Risks/study notes:** Very interface-dense; machine code must respect exact IRQ/MMIO ordering or guest-visible wiring breaks.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gic_common.h`
- **Purpose:** Core shared data model for ARM GIC emulation (state, limits, migration hooks).
- **Important symbols/config:** Architectural limits (`GIC_MAXIRQ`, `GIC_NCPU`, `GIC_MAX_LR`), per-IRQ state (`gic_irq_state`), large `GICState` register/cache layout, hooks `pre_save/post_load`, init helper `gic_init_irqs_and_mmio`.
- **Dependencies/integration:** Sysbus + QOM base; used by concrete GIC classes; includes KVM fd and migration blocker fields.
- **Risks/study notes:** Large mutable shared state with banked secure/non-secure and virtual interfaces is migration-sensitive; verify any field additions against save/load paths.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv3.h`
- **Purpose:** Thin concrete class declaration for ARM GICv3 device type.
- **Important symbols/config:** `TYPE_ARM_GICV3`; `ARMGICv3Class` with `parent_realize`; reuses `GICv3State` from common header.
- **Dependencies/integration:** Built on `arm_gicv3_common.h` abstraction.
- **Risks/study notes:** Almost all behavior lives in common/implementation files; this header mainly stabilizes QOM type surface.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv3_common.h`
- **Purpose:** Shared state/API for GICv3/GICv4-style distributor + redistributor emulation.
- **Important symbols/config:** Limits (`GICV3_MAXIRQ`, redist sizes, LPI start), bitmap helpers/accessors, group/security index constants (`G0/G1/G1NS`, `S/NS`), `GICv3CPUState`, `GICv3State`, init helper `gicv3_init_irqs_and_mmio`, class-selection helper `gicv3_class_name`.
- **Dependencies/integration:** Builds on `arm_gic_common.h`; integrates CPU interfaces, ITS list (`itslist`), optional KVM/HVF backing, DMA address space.
- **Risks/study notes:** Heavy cached-state design (`hppi/hpplpi/hppvlpi`, router target caches) requires strict invalidation logic; LPIs are separately modeled and easy to mishandle.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv3_its_common.h`
- **Purpose:** Shared ITS (Interrupt Translation Service) model interface for GICv3.
- **Important symbols/config:** ITS MMIO sizing/offset macros; `GICv3ITSState` with command queue/table descriptors (`TableDesc`, `CmdQDesc`); class ops include `send_msi`, migration hooks.
- **Dependencies/integration:** Links ITS to parent `GICv3State` and its `itslist`; helper inlines `gicv3_add_its()`/`gicv3_foreach_its()`.
- **Risks/study notes:** Correct MSI translation depends on table descriptor interpretation and command queue ordering; migration blockers indicate backend-specific constraints.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv5.h`
- **Purpose:** TCG-side concrete GICv5 IRS class declaration.
- **Important symbols/config:** `TYPE_ARM_GICV5`; `GICv5` extends `GICv5Common`; per-domain `phys_lpi_config` and cached `hppi`.
- **Dependencies/integration:** Depends on `arm_gicv5_common.h`/types; class carries `parent_realize` and reset phases.
- **Risks/study notes:** Newer model (2025) with evolving architecture; cache coherency for LPI/HPPI state is a key verification area.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv5_common.h`
- **Purpose:** Common IRS base class for GICv5, with properties, SPI state, MMIO/domain layout, and helper APIs.
- **Important symbols/config:** QOM properties (`cpus`, `cpu-iaffids`, `irsid`, `spi-*`); `GICv5SPIState`; per-domain IRS registers; ID register fields; helpers `gicv5_common_init_irqs_and_mmio`, `gicv5_domain_implemented`, `gicv5_spi_state`, `gicv5_class_name`.
- **Dependencies/integration:** Requires ARM CPU objects and optional KVM check; provides DMA AS for in-memory tables.
- **Risks/study notes:** `gicv5_class_name()` exits if KVM enabled (hard failure path); domain-aware SPI lookup can silently return NULL if domain mismatch.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv5_stream.h`
- **Purpose:** Defines CPUIF↔IRS command API modeled after GICv5 stream protocol.
- **Important symbols/config:** Setup API `gicv5_set_gicv5state`; state mutators (`set_priority/enabled/pending/handling/target`), query (`request_config`, `get_hppi`), lifecycle (`activate`, `deactivate`), push notification (`forward_interrupt`).
- **Dependencies/integration:** Uses `ARMCPU` and shared `GICv5Common`/type enums; synchronous function-call simplification under BQL.
- **Risks/study notes:** API assumes BQL-based serialization; concurrency assumptions must stay valid if threading model changes.

### `sources/virtualization-containers/qemu/include/hw/intc/arm_gicv5_types.h`
- **Purpose:** Shared enums/packing for GICv5 interrupt domains/types/modes and encoded INTIDs.
- **Important symbols/config:** `GICv5Domain`, `GICv5IntType`, handling/routing/trigger enums, architected PPI constants, `GICv5PendingIrq`, registerfield macros for `INTID`.
- **Dependencies/integration:** Included by both IRS and CPU interface code.
- **Risks/study notes:** Distinguishes handling mode vs trigger mode explicitly; mixing them is an easy logic bug in implementation code.

### `sources/virtualization-containers/qemu/include/hw/intc/armv7m_nvic.h`
- **Purpose:** Full ARMv7-M/v8-M NVIC state and CPU-facing control API.
- **Important symbols/config:** Limits (`NVIC_MAX_VECTORS`, `NVIC_INTERNAL_VECTORS`), `VecInfo`, secure-banked exception handling (`sec_vectors`, `itns`, banked `prigroup`), rich API for pending/ack/complete/priority queries.
- **Dependencies/integration:** Tied to `ARMCPU` and SysTick device; outputs exception/reset lines.
- **Risks/study notes:** Security banking and derived/lazy-FP exception paths are subtle; cached fields (`vectpending*`, priorities) must be recomputed consistently.

### `sources/virtualization-containers/qemu/include/hw/intc/aspeed_intc.h`
- **Purpose:** ASPEED interrupt controller family base/type declarations (including AST2700 variants).
- **Important symbols/config:** Multiple type strings (`TYPE_ASPEED_2700_*`), pin limits, routing descriptor `AspeedINTCIRQ`, class-configurable layout (`num_lines`, `reg_ops`, `irq_table`, register geometry).
- **Dependencies/integration:** Uses `OrIRQState` gates for fan-in/out wiring; MMIO container + register buffer.
- **Risks/study notes:** Highly table-driven; wrong `irq_table`/`reg_offset` values can misroute IRQ lines silently.

### `sources/virtualization-containers/qemu/include/hw/intc/aspeed_vic.h`
- **Purpose:** Legacy/new ASPEED VIC model state declaration.
- **Important symbols/config:** `ASPEED_VIC_NR_IRQS=51`; bitfields for `raw/select/enable/trigger/sense/dual_edge/event`.
- **Dependencies/integration:** Sysbus MMIO with separate `irq` and `fiq` outputs.
- **Risks/study notes:** Edge/level and polarity combinations (`sense`, `dual_edge`, `event`) are a common source of trigger bugs.

### `sources/virtualization-containers/qemu/include/hw/intc/bcm2835_ic.h`
- **Purpose:** Raspberry Pi BCM2835 interrupt controller state.
- **Important symbols/config:** Named GPIO lines (`gpu-irq`, `arm-irq`); 72 IRQ model split into 64 GPU + 8 ARM; FIQ selection fields.
- **Dependencies/integration:** Single MMIO block with `irq`/`fiq` outputs to ARM core.
- **Risks/study notes:** Mixed-width state (`uint64_t` GPU vs `uint8_t` ARM) needs careful masking/shifting in implementation.

### `sources/virtualization-containers/qemu/include/hw/intc/bcm2836_control.h`
- **Purpose:** BCM2836 local control block (mailboxes, local timer, per-core routing).
- **Important symbols/config:** 4 cores, 4 mailboxes/core; per-core `timercontrol/mailboxcontrol`; local timer registers and routed source state (`irqsrc/fiqsrc`).
- **Dependencies/integration:** Uses `QEMUTimer`; outputs per-core IRQ/FIQ arrays.
- **Risks/study notes:** Multiple derived-status fields from input pins/timer require deterministic recomputation order.

### `sources/virtualization-containers/qemu/include/hw/intc/exynos4210_combiner.h`
- **Purpose:** Samsung Exynos4210 interrupt combiner model.
- **Important symbols/config:** 64 groups × 8 IRQs (`IIC_NIRQ=512`); per-group mask/pending; `output_irq[IIC_NGRP]`.
- **Dependencies/integration:** Sysbus MMIO front-end that aggregates sources into grouped outputs (likely feeding a GIC).
- **Risks/study notes:** External-vs-internal mode flag (`external`) suggests behavior split; verify group indexing and register-set sizing.

### `sources/virtualization-containers/qemu/include/hw/intc/exynos4210_gic.h`
- **Purpose:** Exynos-specific wrapper around generic GIC with per-CPU alias regions.
- **Important symbols/config:** Two-CPU alias arrays for CPU and distributor windows; `DeviceState *gic` backend link.
- **Dependencies/integration:** Composes generic `arm_gic` into SoC address map via alias containers.
- **Risks/study notes:** Alias region mapping must match CPU-specific addressing expectations to avoid guest register cross-talk.

### `sources/virtualization-containers/qemu/include/hw/intc/goldfish_pic.h`
- **Purpose:** Goldfish PIC (Android emulator platform) state.
- **Important symbols/config:** 32 IRQs; `pending/enabled`; optional stats counters and trace index.
- **Dependencies/integration:** MMIO + single IRQ output line.
- **Risks/study notes:** Stats array is fixed 32 entries; any future IRQ count change must keep struct/API in sync.

### `sources/virtualization-containers/qemu/include/hw/intc/grlib_irqmp.h`
- **Purpose:** Minimal public API for GRLIB IRQMP.
- **Important symbols/config:** Type string and ack function `grlib_irqmp_ack(DeviceState*, cpu, intno)`.
- **Dependencies/integration:** Intended for GRLIB/LEON platform code calling explicit ACK path.
- **Risks/study notes:** Header intentionally sparse; most behavior/contracts are hidden in implementation and GRLIB docs.

### `sources/virtualization-containers/qemu/include/hw/intc/heathrow_pic.h`
- **Purpose:** OldWorld PowerMac Heathrow PIC model definitions.
- **Important symbols/config:** Two internal PIC banks (`pics[2]`) each with `events/mask/levels/level_triggered`; total `HEATHROW_NUM_IRQS=64`.
- **Dependencies/integration:** Sysbus MMIO with one output IRQ line.
- **Risks/study notes:** Dual-bank mapping and level-trigger persistence are key for classic Mac OS IRQ behavior fidelity.

### `sources/virtualization-containers/qemu/include/hw/intc/i8259.h`
- **Purpose:** Public interface for legacy x86 i8259 PIC setup and operations.
- **Important symbols/config:** Global `isa_pic`; init APIs (`i8259_init`, `kvm_i8259_init`), runtime queries (`pic_get_output`, `pic_read_irq`).
- **Dependencies/integration:** ISA bus integration point; often chained into IOAPIC/LAPIC setups.
- **Risks/study notes:** Exposes shared global state (`isa_pic`), so ordering/ownership in machine init matters.

### `sources/virtualization-containers/qemu/include/hw/intc/imx_avic.h`
- **Purpose:** Freescale i.MX31 AVIC interrupt controller model.
- **Important symbols/config:** 64 IRQs; control bits (`ABFLAG`, `NIDIS`, `FIDIS`, etc.); pending/enabled/FIQ masks; per-IRQ 4-bit priorities.
- **Dependencies/integration:** MMIO + IRQ/FIQ outputs.
- **Risks/study notes:** Comment says vectors not implemented; guest software expecting full vectored behavior may be limited.

### `sources/virtualization-containers/qemu/include/hw/intc/imx_gpcv2.h`
- **Purpose:** Simple state declaration for i.MX GPCv2 register block.
- **Important symbols/config:** Register array size derived from `0xE00`; generic `regs[]`.
- **Dependencies/integration:** Plain sysbus MMIO peripheral container.
- **Risks/study notes:** No symbolic per-register fields here; maintenance requires external register map reference.

### `sources/virtualization-containers/qemu/include/hw/intc/intc.h`
- **Purpose:** Defines `InterruptStatsProvider` interface class for exposing IRQ statistics/info.
- **Important symbols/config:** Interface type `intctrl`; virtuals `get_statistics()` and `print_info()`.
- **Dependencies/integration:** QOM interface for controllers that can report runtime IRQ counters.
- **Risks/study notes:** `get_statistics()` contract depends on BQL lifetime; callers must not retain pointers past lock drop.

### `sources/virtualization-containers/qemu/include/hw/intc/ioapic.h`
- **Purpose:** External constants/API for IOAPIC models.
- **Important symbols/config:** Pin count `24`; default and secondary MMIO addresses; secondary IRQ base `24`; helper `ioapic_eoi_broadcast()`.
- **Dependencies/integration:** Used by x86 machine wiring and LAPIC/interrupt remapping flow.
- **Risks/study notes:** Secondary IOAPIC constants imply multi-IOAPIC topology assumptions in board code.

### `sources/virtualization-containers/qemu/include/hw/intc/kvm_irqcount.h`
- **Purpose:** Tiny API for tracking/reporting delivered IRQ counts in KVM paths.
- **Important symbols/config:** `kvm_report_irq_delivered`, reset, getter.
- **Dependencies/integration:** KVM instrumentation/telemetry support.
- **Risks/study notes:** Global counter semantics are not described here (scope/threading), so callers should assume process-global behavior unless implementation proves otherwise.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_dintc.h`
- **Purpose:** LoongArch direct interrupt controller type/state definitions.
- **Important symbols/config:** `NR_VECTORS=256`; per-core mapping `DINTCCore` (`cpu`, `parent_irq`, `arch_id`); class has realize/unrealize hooks.
- **Dependencies/integration:** Uses LoongArch virt headers and MMIO.
- **Risks/study notes:** This snippet has no include guard, so multiple-inclusion safety depends on external build/include patterns.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_extioi.h`
- **Purpose:** Concrete LoongArch extioi class (inherits common) plus KVM save/restore hooks.
- **Important symbols/config:** `TYPE_LOONGARCH_EXTIOI`; class fields for realize/reset phases; KVM hooks `kvm_extioi_realize/get/put`.
- **Dependencies/integration:** Built on `loongarch_extioi_common.h`.
- **Risks/study notes:** KVM state versioning via get/put suggests migration ABI sensitivity.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_extioi_common.h`
- **Purpose:** Shared extioi hardware/virtual-extension layout and state.
- **Important symbols/config:** Extensive register offset macros; IRQ/cpu limits (256 IRQs, up to 4 routed CPUs); per-core `ExtIOICore`; feature/config bits for virtual extension.
- **Dependencies/integration:** Sysbus MMIO, CPU routing via `parent_irq[LS3A_INTC_IP]`, class hooks for realize/unrealize/reset/migration.
- **Risks/study notes:** Has parallel “hardware” and `sw_*` mapping state arrays; divergence bugs are a key risk.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_ipi.h`
- **Purpose:** Concrete LoongArch IPI class over shared Loongson IPI common layer.
- **Important symbols/config:** Type `loongarch_ipi`; KVM realize/get/put hooks; class includes reset phases.
- **Dependencies/integration:** Extends `LoongsonIPICommonState`.
- **Risks/study notes:** Like extioi/pic, migration compatibility depends on versioned KVM get/put handlers.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_pch_msi.h`
- **Purpose:** LoongArch PCH MSI bridge/controller declarations.
- **Important symbols/config:** IRQ range 32..255 (`224` IRQs); MMIO region and upper-controller forwarding (`irq_base`, `irq_num`).
- **Dependencies/integration:** Feeds MSI interrupts toward extioi/PCH interrupt stack.
- **Risks/study notes:** No include guard in this snippet; also range constants must stay aligned with parent interrupt fabric expectations.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_pch_pic.h`
- **Purpose:** Concrete LoongArch PCH PIC class over common PIC state.
- **Important symbols/config:** Type `loongarch_pic`; class adds realize/reset phases; KVM hooks `kvm_pic_realize/get/put`.
- **Dependencies/integration:** Inherits from `LoongArchPICCommonState`.
- **Risks/study notes:** Macro `PCH_PIC_NAME(name)` token-pastes string literal and identifier; validate usage sites for intended expansion.

### `sources/virtualization-containers/qemu/include/hw/intc/loongarch_pic_common.h`
- **Purpose:** Shared register/state model for LoongArch PCH PIC.
- **Important symbols/config:** Rich offset map (`INT_MASK`, `ROUTE_ENTRY`, `INT_REQUEST`, etc.); packed ID union; per-IRQ route/MSI vectors; migration hooks in class.
- **Dependencies/integration:** Sysbus MMIO + `parent_irq[64]` outputs; used by concrete KVM/TCG variants.
- **Risks/study notes:** 64-bit register fields with byte-level route/vector tables require careful endian/width handling.

### `sources/virtualization-containers/qemu/include/hw/intc/loongson_ipi.h`
- **Purpose:** Concrete Loongson IPI class declaration.
- **Important symbols/config:** Type `loongson_ipi`; class has realize/unrealize; instance adds `ipi_mmio_mem`.
- **Dependencies/integration:** Extends `loongson_ipi_common`.
- **Risks/study notes:** Minimal wrapper; behavior lives in common/impl code.

### `sources/virtualization-containers/qemu/include/hw/intc/loongson_ipi_common.h`
- **Purpose:** Common per-core IPI/mailbox state and IOCSR access helpers.
- **Important symbols/config:** `IPICore` state (`status/en/set/clear/buf`); class virtuals for IOCSR AS lookup and CPU-by-arch-id mapping; read/write helpers; IOCSR offset macros.
- **Dependencies/integration:** CPU-specific address-space callbacks make this a cross-layer integration point.
- **Risks/study notes:** Addressing via arch IDs and per-core mail buffers is error-prone; boundary checks around offsets are critical.

### `sources/virtualization-containers/qemu/include/hw/intc/loongson_liointc.h`
- **Purpose:** Very small type declaration for Loongson local I/O interrupt controller.
- **Important symbols/config:** Type string + instance checker only.
- **Dependencies/integration:** Depends on implementation elsewhere.
- **Risks/study notes:** Header provides no state/API detail; research must continue in corresponding source files.

### `sources/virtualization-containers/qemu/include/hw/intc/m68k_irqc.h`
- **Purpose:** Motorola 680x0 IRQ controller state/type and level constants.
- **Important symbols/config:** 7 interrupt levels, autovector base `25`, runtime `ipr`, attached `ArchCPU *cpu`, stats per level.
- **Dependencies/integration:** Sysbus-like QOM object integrated with m68k CPU exception model.
- **Risks/study notes:** Level-to-autovector mapping correctness is key for guest exception dispatch.

### `sources/virtualization-containers/qemu/include/hw/intc/mips_gic.h`
- **Purpose:** Comprehensive MIPS GIC register map, bitfields, and state declarations.
- **Important symbols/config:** Default base/size, shared/local/user section offsets, many register masks, IRQ/VP limits (`GIC_MAX_VPS=32`, `GIC_MAX_INTRS=256`), `MIPSGICState` with per-IRQ and per-VP state.
- **Dependencies/integration:** Couples to MIPS CPU/env and GIC timer model.
- **Risks/study notes:** Very macro-heavy map; one visible typo risk: `GIC_SH_CONFIG_PVPS_MSK` references `GIC_SH_CONFIG_NUMVPS_SHF` not defined in this snippet (verify in source tree).

### `sources/virtualization-containers/qemu/include/hw/intc/ppc-uic.h`
- **Purpose:** PPC4xx Universal Interrupt Controller model definition and interface contract.
- **Important symbols/config:** Properties (`cpu`, `dcr-base`, `use-vectors`), 32 inputs, two outputs (`INT`, `CINT`), full register state (`uicsr/uicer/uiccr/...`).
- **Dependencies/integration:** Extends `Ppc4xxDcrDeviceState` (DCR-mapped peripheral) rather than plain MMIO-only sysbus behavior.
- **Risks/study notes:** Vector vs non-vector mode is property-driven and guest-visible; DCR base conflicts are board-integration risk.

### `sources/virtualization-containers/qemu/include/hw/intc/realview_gic.h`
- **Purpose:** RealView board-specific wrapper embedding a generic GIC inside a container region.
- **Important symbols/config:** `RealViewGICState` has `MemoryRegion container` and embedded `GICState gic`.
- **Dependencies/integration:** Bridges board model to `arm_gic` implementation.
- **Risks/study notes:** Embedded `GICState` (not pointer) means lifecycle/migration hooks must match composed-object expectations.

### `sources/virtualization-containers/qemu/include/hw/intc/riscv_aclint.h`
- **Purpose:** RISC-V ACLINT MTIMER/SWI device types, state, and factory helpers.
- **Important symbols/config:** Separate types for mtimer and swi; create helpers with hart ranges and base offsets; default constants for sizes/frequency/hart cap.
- **Dependencies/integration:** Sysbus MMIO with per-hart IRQ arrays and timer objects; includes VMSTATE helper macro for timer pointer varrays.
- **Risks/study notes:** Hart indexing (`hartid_base`, `num_harts`) and aperture layout must align with machine CPU numbering.

### `sources/virtualization-containers/qemu/include/hw/intc/riscv_aplic.h`
- **Purpose:** RISC-V APLIC state and construction API (AIA component).
- **Important symbols/config:** Dynamic sizing macros; domain state arrays (`sourcecfg/state/target/...`), parent/child topology, config flags (`msimode`, `mmode`, KVM split mode), create and helper APIs.
- **Dependencies/integration:** Integrates with IMSIC or KVM AIA split mode; supports hierarchical APLIC via child list.
- **Risks/study notes:** Tree topology (`children`, `num_children`) and KVM/emulated mode selection can diverge if not configured consistently.

### `sources/virtualization-containers/qemu/include/hw/intc/riscv_imsic.h`
- **Purpose:** RISC-V IMSIC incoming-message interrupt controller declarations.
- **Important symbols/config:** MMIO geometry macros (page/group/hart/guest sizing), per-context delivery/threshold/state arrays, create API.
- **Dependencies/integration:** Complements APLIC in AIA systems; per-hart per-page interrupt contexts.
- **Risks/study notes:** Guest/hart/page sizing math is central; off-by-one in `num_pages/num_irqs` mapping can corrupt context routing.

### `sources/virtualization-containers/qemu/include/hw/intc/rx_icu.h`
- **Purpose:** Renesas RX ICU model with per-source trigger mode and rich register state.
- **Important symbols/config:** Trigger enum (`level`, falling/rising/both edges), 256 IRQ sources, software IRQ index `SWI=27`, control arrays (`ir`, `ier`, `ipr`, `nmi*`), output lines.
- **Dependencies/integration:** Sysbus MMIO, maps source levels/sense into CPU IRQ/FIR/SWI outputs.
- **Risks/study notes:** Variable-size map/sense tables (`map`, `init_sense`, `nr_sense`) imply board-dependent configuration; ensure initialization completeness.

### `sources/virtualization-containers/qemu/include/hw/intc/sifive_plic.h`
- **Purpose:** SiFive-style RISC-V PLIC controller interface/state and factory API.
- **Important symbols/config:** Address-context descriptor `PLICAddr`; dynamic arrays for priorities/pending/enable/claimed; config bases/strides; M/S external IRQ outputs; creation parameters expose full register map layout.
- **Dependencies/integration:** Central external interrupt router for many RISC-V boards/harts.
- **Risks/study notes:** Memory footprint and indexing depend on `num_sources/num_harts/num_addrs`; miscomputed strides break guest register ABI.

### `sources/virtualization-containers/qemu/include/hw/intc/xlnx-pmu-iomod-intc.h`
- **Purpose:** Xilinx PMU I/O module interrupt controller model definition.
- **Important symbols/config:** Register count constant (`XLNXPMUIOINTC_R_MAX`); config sub-struct (`intr_size`, `level_edge`, `positive`); register storage + `RegisterInfo` metadata.
- **Dependencies/integration:** Uses QEMU register framework (`hw/core/register.h`), MMIO, single parent IRQ output.
- **Risks/study notes:** Register-framework models depend on accurate `regs_info` metadata; polarity/edge config fields drive behavior across all inputs.

### `sources/virtualization-containers/qemu/include/hw/intc/xlnx-zynqmp-ipi.h`
- **Purpose:** Xilinx ZynqMP IPI block model declarations.
- **Important symbols/config:** `NUM_IPIS=11`; IRQ outputs split into trigger and observe buses (`irq_trig_out[]`, `irq_obs_out[]`); compact register bank with `RegisterInfo`.
- **Dependencies/integration:** Sysbus MMIO with one local IRQ plus fan-out signals to peer processors/agents.
- **Risks/study notes:** Dual output arrays indicate two semantic channels; integration must connect both correctly for realistic inter-processor signaling.

