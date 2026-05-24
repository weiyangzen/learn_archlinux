# Research: sources/virtualization-containers/qemu/hw/i386/x86-iommu-stub.c

Source group: `group-036251-d36473c7f6e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/i386/x86-common.c`

**Purpose**  
Central x86 machine bring-up/helpers: CPU creation/hotplug lifecycle, APIC/GSI wiring, Linux/PVH/multiboot kernel loading, initrd/dtb/fw_cfg population, and BIOS ROM mapping/reload.

**Important symbols/configuration**  
- `x86_cpus_init()`: computes `apic_id_limit`, enforces KVM x2APIC requirements, creates initial vCPUs.  
- `x86_cpu_pre_plug()/x86_cpu_plug()/x86_cpu_unplug_*()`: validates topology/APIC ID mapping, ACPI hotplug mediation, fw_cfg/CMOS CPU count updates.  
- `x86_find_cpu_slot()`: binary-searches `ms->possible_cpus` by APIC ID (assumes sorted APIC IDs).  
- `gsi_handler()`, `ioapic_init_gsi()`, `ioapic_init_secondary()`: routes GSIs to PIC/IOAPIC (with Xen-specific bypass path).  
- `x86_load_linux()`: detects Linux boot protocol vs multiboot vs ELF/PVH, loads kernel/setup/initrd/dtb, writes fw_cfg entries, SEV hash path.  
- BIOS paths: `x86_bios_rom_init()`, `x86_bios_rom_reload()`, `x86_isa_bios_init()`.

**Dependencies**  
- QOM/QDev, fw_cfg, ACPI hotplug interface, RTC CMOS (`mc146818`), KVM/TDX/SEV hooks, multiboot/ELF loaders, ROM loader, Xen event-channel integration.

**Integration role**  
Acts as the x86 machine “glue” between machine configuration (`-smp`, topology, firmware), hypervisor capabilities (KVM/Xen/confidential-VM), and guest-visible boot/interrupt/firmware state.

**Risks**  
- Heavy use of `exit(1)` on config/load errors: whole process abort semantics.  
- `x86_cpu_plug()` assumes `x86_find_cpu_slot()` succeeds (pre-plug invariant).  
- `x86_apic_cmp()` subtracts IDs directly; usually safe here but comparator subtraction can overflow in general.  
- Global `pvh_start_addr` introduces shared mutable state in ELF note parsing flow.  
- Error string `"Boot CPU is unpluggable"` appears semantically inverted (likely means “not unpluggable”).

**Study notes**  
Track call order across machine init and hotplug paths; verify `possible_cpus` sorting guarantee; trace fw_cfg keys consumed by firmware (`FW_CFG_*`) and option ROM selection (`pvh.bin` vs `linuxboot_dma.bin`).

---

## `sources/virtualization-containers/qemu/hw/i386/x86-cpu.c`

**Purpose**  
Runtime CPU interrupt/timer helpers for x86: TSC source, PIC-to-CPU IRQ dispatch, APIC/PIC interrupt retrieval, current APIC accessor.

**Important symbols/configuration**  
- `cpu_get_tsc()`: returns `cpus_get_elapsed_ticks()`.  
- `pic_irq_request()`: delivers PIC IRQ via APIC when enabled and userspace irqchip, otherwise raises/reset `CPU_INTERRUPT_HARD`.  
- `cpu_get_pic_interrupt()`: APIC-first path when irqchip is userspace; otherwise PIC read.  
- `x86_allocate_cpu_irq()`: allocates IRQ sink bound to `pic_irq_request()`.

**Dependencies**  
- APIC/PIC interfaces (`apic_*`, `pic_read_irq`, `isa_pic`), accelerator checks (`kvm_irqchip_in_kernel`, `whpx_irqchip_in_kernel`), CPU iteration macros.

**Integration role**  
Bridges legacy PIC signaling and local APIC behavior across accelerator modes (TCG/KVM/WHPX), shaping guest interrupt delivery semantics.

**Risks**  
Behavior differs significantly by irqchip mode; misconfiguration/debugging can be non-obvious because delivery path changes dynamically.

**Study notes**  
Read together with APIC device code and machine interrupt wiring in `x86-common.c` for full end-to-end IRQ flow.

---

## `sources/virtualization-containers/qemu/hw/i386/x86-iommu-stub.c`

**Purpose**  
Compile-time fallback stubs when x86 IOMMU emulation is unavailable/disabled.

**Important symbols/configuration**  
- `x86_iommu_iec_register_notifier()`: no-op.  
- `x86_iommu_get_default()`: returns `NULL`.  
- `x86_iommu_ir_supported()`: always `false`.

**Dependencies**  
Only `x86-iommu.h` interface contract.

**Integration role**  
Provides link-safe defaults so common x86 code can call IOMMU helpers without `#ifdef` sprawl.

**Risks**  
Silent no-op behavior can mask missing IOMMU functionality if callers do not check `NULL`/false paths carefully.

**Study notes**  
Compare with full implementation in `x86-iommu.c` to identify required caller-side capability checks.

---

## `sources/virtualization-containers/qemu/hw/i386/x86-iommu.c`

**Purpose**  
Common x86 IOMMU base implementation: notifier fanout, MSI message synthesis from remapping metadata, default-device discovery, base realize/property logic, abstract type registration.

**Important symbols/configuration**  
- IEC notifier API: `x86_iommu_iec_register_notifier()`, `x86_iommu_iec_notify_all()`.  
- IRQ remap helper: `x86_iommu_irq_to_msi_message()`.  
- Device lookup: `x86_iommu_get_default()` via `PCMachineState::iommu`.  
- Realize gate: `x86_iommu_realize()` validates PC machine support and irqchip compatibility.  
- Properties: `intremap` (`OnOffAuto`), `device-iotlb`, `dma-translation`.  
- `x86_iommu_ir_supported()`: true when `intr_supported == ON`.

**Dependencies**  
- QOM type system, PC machine model, KVM irqchip mode introspection, MSI structures, QLIST.

**Integration role**  
Defines shared policy/mechanics used by concrete Intel/AMD IOMMU devices, especially around interrupt remapping and kernel-irqchip constraints.

**Risks**  
- `intremap=auto` default flips based on irqchip mode; behavior may surprise users.  
- Enforces incompatibility with `kernel-irqchip=on` for IR; config errors surface at realize time.

**Study notes**  
Follow concrete subclasses’ `realize` methods to see how this abstract base is extended and where DMA translation/device-IOTLB properties are consumed.

---

## `sources/virtualization-containers/qemu/hw/i386/x86.c`

**Purpose**  
Defines base x86 machine type behavior: CPU topology/APIC-ID mapping, possible CPU inventory, NMI broadcast, SMM/ACPI/PIT/PIC feature toggles, OEM/ACPI identity fields, SGX EPC property, and class registration.

**Important symbols/configuration**  
- Topology helpers: `init_topo_info()`, `x86_cpu_apic_id_from_index()`, `x86_possible_cpu_arch_ids()`, `x86_cpu_index_to_props()`.  
- NUMA default mapping: `x86_get_default_cpu_node_id()`.  
- NMI fanout: `x86_nmi()`.  
- Capability checks: `x86_machine_is_smm_enabled()`, `x86_machine_is_acpi_enabled()`.  
- QOM properties: `smm`, `acpi`, `pit`, `pic`, `oem-id` (<=6), `oem-table-id` (<=8), `bus-lock-ratelimit`, `sgx-epc`.  
- Class hooks: `possible_cpu_arch_ids`, `kvm_type`, NMI interface handler.

**Dependencies**  
- QAPI visitor/property plumbing, topology helpers (`x86_topo_ids_from_apicid`, `x86_apicid_from_cpu_idx`), KVM SMM probing, NMI/APIC interfaces.

**Integration role**  
Provides the abstract x86 machine contract consumed by concrete PC machine types; centralizes policy for topology exposure and machine-level knobs.

**Risks**  
- `possible_cpus` is cached and asserted against `max_cpus`; late `-smp` mutation is fatal by design.  
- `strncpy` for OEM fields depends on preinitialized storage/length discipline; validation only enforces max length.  
- `x86_machine_is_smm_enabled()` may `exit(1)` when user forces unsupported SMM.

**Study notes**  
Use as the anchor for understanding how `MachineClass` callbacks feed CPU hotplug paths in `x86-common.c` and CPU runtime logic in `x86-cpu.c`.

