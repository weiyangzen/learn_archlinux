# Research: sources/virtualization-containers/qemu/hw/intc/allwinner-a10-pic.c

Source group: `group-036258-e9ee6ce2d7d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/intc/Kconfig`
- **Purpose:** Declares build-time interrupt-controller feature symbols for QEMU `hw/intc`, including legacy PICs, APIC/GIC families, RISC-V/LoongArch/S390 controllers.
- **Important symbols/config:** `APIC`, `IOAPIC`, `I8259`, `ARM_GIC`, `ARM_GICV3`, `ARM_GIC_KVM`, `RISCV_APLIC/IMSIC`, `SIFIVE_PLIC`, LoongArch PCH/MSI blocks, etc.
- **Dependency model:** Uses `select` for implied capabilities (`MSI_NONBROKEN`, `ISA_BUS`, `UNIMP`) and `depends on` for hard constraints (`KVM`, `TCG`, architecture-specific base symbols).
- **Integration role:** Central wiring point controlling which intc implementations are compiled and which MSI/legacy interrupt paths are enabled globally.
- **Risks/study notes:** `select` can force symbols on without propagating all semantic constraints; verify Kconfig dependency chains when adding new controllers or MSI-capable devices.

### FILE: `sources/virtualization-containers/qemu/hw/intc/allwinner-a10-pic.c`
- **Purpose:** SysBus emulation of the Allwinner A10 PIC with MMIO register interface and IRQ/FIQ outputs.
- **Important symbols/config:** `aw_a10_pic_update()`, `aw_a10_pic_set_irq()`, register handlers, `vmstate_aw_a10_pic`, `TYPE_AW_A10_PIC`, arrays sized by `AW_A10_PIC_REG_NUM`.
- **Dependencies:** QEMU IRQ core (`qemu_set_irq`), bit helpers (`ctz32`, `deposit32`), SysBus/MMIO framework, migration VMState.
- **Integration role:** Converts incoming GPIO interrupt levels into pending/masked state, computes vector, and drives parent IRQ/FIQ lines to CPU/SoC model.
- **Risks/study notes:** `enable[]` is tracked but not used in arbitration path (mask/pending/select dominate); confirm this matches hardware model intent. Guest-error logging exists for bad offsets; Linux-compatible quirk: writes to read-only pending register are ignored.

### FILE: `sources/virtualization-containers/qemu/hw/intc/apic.c`
- **Purpose:** Full x86 local APIC device model (xAPIC/x2APIC, MMIO/MSR accesses, IPI delivery, timer, MSI injection, VAPIC sync).
- **Important symbols/config:** global `local_apics`, delivery paths (`apic_deliver*`, `apic_get_delivery_bitmask`), base-mode transitions (`apic_set_base*`), timer path, register read/write switch tables, `apic_send_msi()`.
- **Dependencies:** i8259 PIC, IOAPIC EOI broadcast, PCI MSI encoding, KVM/MSHV hooks, CPU interrupt APIs, APIC common class.
- **Integration role:** Core interrupt routing hub for x86 machines: receives device/MSI interrupts, arbitrates APIC state, signals vCPU interrupt lines, interoperates with legacy PIC and IOAPIC.
- **Risks/study notes:** Complex mode transitions and broadcast semantics are fragile. `APIC_DM_LOWPRI` arbitration is simplified (`XXX`). VAPIC sync relies on ordering barriers (`smp_wmb`) and cross-thread correctness.

### FILE: `sources/virtualization-containers/qemu/hw/intc/apic_common.c`
- **Purpose:** Shared APIC framework used by emulated APIC and kernel-backed variants: lifecycle, reset policy, VMState, common CPU-facing helpers.
- **Important symbols/config:** `cpu_set_apic_base/tpr`, `apic_init_reset`, `apic_reset_common`, `vmstate_apic_common` (+ SIPI subsection), class callbacks (`set_base`, `set_tpr`, `pre_save`, `post_load`).
- **Dependencies:** QOM device model, migration core, optional VAPIC helper device, KVM IRQ-delivery accounting.
- **Integration role:** Provides stable APIC ABI/state across implementations and migration; enforces APIC identity/property handling (`id`, x2APIC checks).
- **Risks/study notes:** Global `apic_report_tpr_access` affects behavior across instances. Migration correctness depends on subclass callbacks executing consistently.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gic.c`
- **Purpose:** Emulated ARM GICv1/v2/11MPCore implementation, including distributor, CPU interface, and optional virtualization interface paths.
- **Important symbols/config:** `gic_update_internal`, `gic_set_irq`, `gic_acknowledge_irq`, `gic_complete_irq`, dist/cpu/hyp MMIO handlers, security/group handling, LR/MISR maintenance logic.
- **Dependencies:** `gic_internal.h` macros/state layout, SysBus/MMIO/IRQ APIs, KVM capability check for user irqchip, qtest mode behavior.
- **Integration role:** Main interrupt controller for many ARM board/CPU models; handles SPI/PPI/SGI delivery, priority/preemption, secure/non-secure banking, optional virtual GIC behavior.
- **Risks/study notes:** Heavy register-path complexity and many architectural corner cases (UNPREDICTABLE behaviors approximated by QEMU choices). Update scans are O(num_irq * num_cpu), affecting scale.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gic_common.c`
- **Purpose:** Common base for ARM GICv1/v2 emulated and KVM-backed devices: validation, reset defaults, VMState schema, common MMIO/IRQ wiring.
- **Important symbols/config:** `gic_init_irqs_and_mmio()`, `arm_gic_common_realize()`, `arm_gic_common_reset_hold()`, `vmstate_gic` + virt subsection, properties (`num-cpu`, `num-irq`, `revision`, security/virt flags).
- **Dependencies:** SysBus, migration, Linux boot interface hook (`arm_linux_init`), `gic_internal.h`.
- **Integration role:** Ensures consistent device shape and migratable state regardless of backend; sets up IRQ lines and memory regions expected by board code.
- **Risks/study notes:** Strict realization constraints (IRQ multiple-of-32, virt-only-on-v2, no security extn on 11MPCore). Boot mode (`secure_boot`) alters reset grouping behavior.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gic_kvm.c`
- **Purpose:** KVM in-kernel VGICv2 frontend: IRQ injection bridge, kernel device creation, register-level save/restore translation for migration.
- **Important symbols/config:** `kvm_arm_gic_set_irq()`, `kvm_arm_gic_get()/put()`, per-field translators (`translate_*`), `kvm_gicd_access/kvm_gicc_access`, migration blocker logic.
- **Dependencies:** KVM device API (`KVM_DEV_TYPE_ARM_VGIC_V2`), VGIC attribute groups, migration blocker subsystem, shared GIC state structures.
- **Integration role:** Replaces userspace emulation path with kernel irqchip while preserving QEMU-visible state/migration interfaces where supported.
- **Risks/study notes:** Explicitly rejects security/virtualization extensions in this path. Migration depends on kernel capabilities (`dev_fd`/save-restore support); ordering of restored register groups is critical.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv2m.c`
- **Purpose:** Emulates GICv2m MSI frame (SBSA-style) that maps MSI writes to GIC SPI pulses.
- **Important symbols/config:** MMIO regs `V2M_MSI_TYPER`, `V2M_MSI_SETSPI_NS`, `V2M_MSI_IIDR`; properties `base-spi`, `num-spi`; `gicv2m_set_irq`.
- **Dependencies:** SysBus IRQ outputs, MSI globals (`msi_nonbroken`), KVM IRQFD routing toggles.
- **Integration role:** Bridge for PCI/MSI-capable devices on GICv2 systems lacking native ITS/GICv3 LPIs.
- **Risks/study notes:** Bounds checking prevents invalid SPI windows; only one non-secure frame modelled, optional ID registers mostly stubbed to zero.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3.c`
- **Purpose:** Emulated GICv3 runtime logic for interrupt pending/arbitration/update and external IRQ ingestion.
- **Important symbols/config:** `gicd_int_pending`, `gicr_int_pending`, priority chooser `irqbetter`, update pipeline (`gicv3_update`, `gicv3_full_update`, redistributor updates), `gicv3_set_irq`.
- **Dependencies:** `gicv3_internal.h` for dist/redist register ops and CPU-interface update functions, SysBus wiring from common layer.
- **Integration role:** Performance-sensitive “state engine” deciding highest-priority pending interrupt per CPU and driving IRQ/FIQ/NMI outputs.
- **Risks/study notes:** Correctness depends on cached HPPI invalidation rules; subtle interactions with LPIs/NMIs and group-enable masks. Partial-range updates may trigger full recompute fallback.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_common.c`
- **Purpose:** Shared GICv3/v4 common layer: property validation, CPU/redistributor construction, reset policy, migration schema and compatibility hooks.
- **Important symbols/config:** migration compatibility fix `gicv3_gicd_no_migration_shift_bug_post_load`, `vmstate_gicv3` (+ CPU/virt/NMI/GICv4 subsections), `gicv3_init_irqs_and_mmio()`, class selection helper `gicv3_class_name()`.
- **Dependencies:** QOM/SysBus/migration, CPU affinity properties, optional KVM/WHPX/HVF backends, Linux boot interface.
- **Integration role:** Defines stable device contract and backend selection for ARM GICv3 family across TCG and accelerator modes.
- **Risks/study notes:** Migration compatibility logic is nontrivial and backend-sensitive (KVM historical bitmap-shift bug). Redistributor region capacity must exactly match `num-cpu`; LPI mode requires `sysmem` link.

