# Research: sources/virtualization-containers/qemu/hw/i386/e820_memory_layout.c

Source group: `group-036248-641add150409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/i386/Kconfig`
- **Purpose:** Declares i386 machine/feature build options and dependency graph for PC, I440FX, Q35, MicroVM, Nitro Enclave, IOMMU, and security extensions.
- **Important symbols/configuration:** `PC` is central (implies many devices/features); `I440FX`, `Q35`, `ISAPC`, `MICROVM` are machine families; `SEV`/`TDX` select `X86_FW_OVMF`; `VTD`/`AMD_IOMMU` route through `X86_IOMMU`; `PC_ACPI` gates ACPI extras.
- **Dependencies:** Strong ties to `KVM`, `X86_64`, `I386`, `FDT`, `LIBCBOR`, `GNUTLS`, `VHOST_USER`, `IOMMUFD`.
- **Integration role:** Drives what codepaths in `hw/i386/*` are compiled/enabled and what firmware/device surface guests observe.
- **Risks:** Heavy use of `imply` can produce surprising feature sets; security features (`SEV/TDX/SGX`) require correct host/runtime support.
- **Study notes:** Track `select` vs `imply` semantics carefully when debugging “feature exists but is disabled” behavior.

### `sources/virtualization-containers/qemu/hw/i386/acpi-build.c`
- **Purpose:** Main ACPI table construction pipeline for x86 PC/Q35 guests (DSDT/FADT/MADT/HPET/NUMA/IOMMU/TPM/CXL/etc.) and runtime exposure via fw_cfg/ROM blobs.
- **Important symbols/configuration:** `AcpiPmInfo`, `AcpiMiscInfo`, `AcpiBuildState`; `build_dsdt()`, `build_srat()`, `build_dmar_q35()`, `build_amd_iommu()`, `acpi_build()`, `acpi_setup()`; table size alignment constants.
- **Dependencies:** QOM object properties (PIIX4/ICH9/PCI hosts), AML builders (`aml_*`), BIOS linker loader, TPM/NVDIMM/CXL/NUMA/IOMMU subsystems, fw_cfg.
- **Integration role:** Converts machine topology + device state into guest firmware ABI; central handshake point between board models and guest OS ACPI discovery.
- **Risks:** Large compatibility surface (Windows/Linux/old guests); table size/layout changes can break migration/firmware expectations; many optional features behind `#ifdef` and runtime presence checks.
- **Study notes:** Follow flow `acpi_setup()` → `acpi_build()` → per-table builders; compare i440fx vs q35 branches; focus on `_CRS`, `_PRT`, hotplug GPE methods, and IOMMU table generation.

### `sources/virtualization-containers/qemu/hw/i386/acpi-build.h`
- **Purpose:** Public interface for i386 ACPI build helpers.
- **Important symbols/configuration:** `x86_nvdimm_acpi_dsmio`, `acpi_setup()`, `acpi_get_i386_pci_host()`, `acpi_build_madt_standalone()`.
- **Dependencies:** ACPI defs and machine/object types.
- **Integration role:** Connects board init code to ACPI generation entry points.
- **Risks:** Minimal; header/API drift if implementation signatures evolve.
- **Study notes:** Use as index for primary ACPI entry functions.

### `sources/virtualization-containers/qemu/hw/i386/acpi-common.c`
- **Purpose:** Shared MADT-building logic used by multiple x86 machine types.
- **Important symbols/configuration:** `pc_madt_cpu_entry()` (APIC vs x2APIC entries), `acpi_build_madt()` (IOAPIC, IRQ overrides, NMI structures).
- **Dependencies:** CPU arch-id list, ACPI table emit helpers, x86 machine flags (`pic`, `ioapic2`, irq mask).
- **Integration role:** Supplies APIC topology/interrupt model ACPI data consumed by guest OS boot and CPU hotplug handling.
- **Risks:** Subtle guest compatibility issues if APIC/x2APIC selection or override flags are wrong.
- **Study notes:** Verify how disabled-but-possible CPUs are still emitted for hotplug compatibility.

### `sources/virtualization-containers/qemu/hw/i386/acpi-common.h`
- **Purpose:** Declarations for shared i386 ACPI table builders.
- **Important symbols/configuration:** `ACPI_BUILD_IOAPIC_ID`, prototypes for `pc_madt_cpu_entry` and `acpi_build_madt`.
- **Dependencies:** Board/BIOS linker/x86 headers.
- **Integration role:** Shared contract between ACPI builder modules.
- **Risks:** Low.
- **Study notes:** Useful quick reference for MADT-related API.

### `sources/virtualization-containers/qemu/hw/i386/acpi-microvm.c`
- **Purpose:** ACPI generation for `microvm` machine (hardware-reduced ACPI, GED-based power/reset/events, virtio-mmio focus).
- **Important symbols/configuration:** `build_dsdt_microvm()`, `acpi_build_microvm()`, `acpi_setup_microvm()`; GED sleep/reset registers in FADT; optional PCIe (`gpex`), xHCI, virtio-mmio AML generation.
- **Dependencies:** `microvm` machine state, GED device, virtio-acpi/mmio helpers, fw_cfg, MADT builder.
- **Integration role:** Provides minimal ACPI surface aligned to microvm design (less legacy chipset emulation).
- **Risks:** Device discovery depends on naming/index assumptions for virtio-mmio bus children; runtime updates intentionally absent.
- **Study notes:** Contrast with `acpi-build.c` to understand reduced complexity and ACPI v2+ (`XSDT`/RSDP rev 2) path.

### `sources/virtualization-containers/qemu/hw/i386/acpi-microvm.h`
- **Purpose:** MicroVM ACPI setup API declaration.
- **Important symbols/configuration:** `acpi_setup_microvm(MicrovmMachineState *)`.
- **Dependencies:** `microvm.h`.
- **Integration role:** Entry point used by microvm board initialization.
- **Risks:** Low.
- **Study notes:** Thin interface only.

### `sources/virtualization-containers/qemu/hw/i386/amd_iommu-stub.c`
- **Purpose:** Stub fallback for AMD IOMMU extended feature register helper.
- **Important symbols/configuration:** `amdvi_extended_feature_register()` returns `AMDVI_DEFAULT_EXT_FEATURES`.
- **Dependencies:** `amd_iommu.h`.
- **Integration role:** Ensures symbol availability in builds where full behavior may be substituted/minimal.
- **Risks:** Feature bits may be less dynamic than full implementation expectations if stub is linked.
- **Study notes:** Compare with full `amd_iommu.c` version (adds `xtsup`/HATS behavior).

### `sources/virtualization-containers/qemu/hw/i386/amd_iommu.c`
- **Purpose:** Full AMD-Vi emulation: MMIO registers, command/event logs, device-table/page-table translation, IOTLB, interrupt remapping, notifier sync, PCI/sysbus realize/reset, migration state.
- **Important symbols/configuration:** `AMDVIAddressSpace`, `AMDVIIOTLBEntry`; translation path `amdvi_translate()`/`amdvi_do_translate()`/`fetch_pte()`; invalidation handlers (`amdvi_inval_*`); notifier sync (`amdvi_sync_shadow_page_table_range`); properties `xtsup`, `pci-id`, `dma-remap`.
- **Dependencies:** PCI/MSI/APIC/KVM, x86 IOMMU core, memory regions + IOMMU notifier framework, DMA memory access APIs, QOM type system.
- **Integration role:** Hooks into PCI bus IOMMU ops and interrupt remapping pipeline; also feeds ACPI IVRS via data in `AMDVIState`.
- **Risks:** High complexity around invalidation correctness, large-page mapping sync, notifier semantics, and migration state consistency; several comments note fragile assumptions (partial register writes).
- **Study notes:** Trace lifecycle: realize → MMIO config → command processing → translation/notifier updates; pay attention to `dma-remap` gating MAP notifiers and x2APIC/`xtsup` constraints.

### `sources/virtualization-containers/qemu/hw/i386/amd_iommu.h`
- **Purpose:** AMD-Vi constants, bitfields, data structures, and type declarations.
- **Important symbols/configuration:** MMIO offsets/masks, command IDs, DTE/PTE macros, feature/capability bits, interrupt remap formats (`irte`, `irte_ga`), `AMDVIState`/`AMDVIPCIState`.
- **Dependencies:** PCI, x86 IOMMU core, QOM.
- **Integration role:** Shared contract for implementation and related ACPI/table code.
- **Risks:** Macro-heavy bit arithmetic is error-prone; correctness depends on strict spec alignment.
- **Study notes:** Keep this open while reading `.c`; many helpers directly encode spec fields.

### `sources/virtualization-containers/qemu/hw/i386/e820_memory_layout.c`
- **Purpose:** Maintains runtime-built E820 memory map table and exposes it to firmware generators.
- **Important symbols/configuration:** global `e820_table`, `e820_entries`, `e820_done`; APIs `e820_add_entry`, `e820_get_table`, `e820_get_entry`.
- **Dependencies:** GLib allocation, endian helpers.
- **Integration role:** Feeds fw_cfg `etc/e820` and SMBIOS memory-area derivation.
- **Risks:** Global mutable state; after `e820_get_table()` sets done flag, further additions assert-fail.
- **Study notes:** Ordering matters: all regions must be added before finalization.

### `sources/virtualization-containers/qemu/hw/i386/e820_memory_layout.h`
- **Purpose:** E820 types/entry layout and API declarations.
- **Important symbols/configuration:** `E820_RAM/RESERVED/ACPI/NVS/UNUSABLE`, packed/aligned `struct e820_entry`.
- **Dependencies:** QEMU packing macros.
- **Integration role:** ABI for E820 producers/consumers in x86 machine code.
- **Risks:** Structure packing/alignment must remain stable for firmware consumption.
- **Study notes:** Type constants are guest-visible semantics.

### `sources/virtualization-containers/qemu/hw/i386/fw_cfg.c`
- **Purpose:** x86-specific fw_cfg population: ACPI blob refs, E820 file, SMBIOS files, NUMA/channel data, feature-control MSR payload, and ACPI DSDT fw_cfg device AML.
- **Important symbols/configuration:** `fw_cfg_arch_create()`, `fw_cfg_add_e820()`, `fw_cfg_build_smbios()`, `fw_cfg_build_feature_control()`, `fw_cfg_add_acpi_dsdt()`.
- **Dependencies:** fw_cfg core, ACPI helpers, SMBIOS generator, E820 table, CPU CPUID/MSR feature probing, NUMA state, HPET.
- **Integration role:** Main firmware interface glue between QEMU machine state and BIOS/guest early boot data sources.
- **Risks:** Historical compatibility trap around `FW_CFG_MAX_CPUS` meaning APIC-ID limit; SMBIOS/e820 ordering dependencies.
- **Study notes:** Follow comments on legacy ABI constraints; check how ACPI/fw_cfg AML advertises IO window (`QEMU0002` device).

### `sources/virtualization-containers/qemu/hw/i386/fw_cfg.h`
- **Purpose:** Declarations and x86 fw_cfg key constants.
- **Important symbols/configuration:** `FW_CFG_IO_BASE`, `FW_CFG_ACPI_TABLES`, `FW_CFG_SMBIOS_ENTRIES`, `FW_CFG_IRQ0_OVERRIDE`, `FW_CFG_HPET`; function prototypes.
- **Dependencies:** board/pc/fw_cfg headers.
- **Integration role:** Shared interface for board code to create/populate fw_cfg.
- **Risks:** Low; key IDs are ABI-sensitive.
- **Study notes:** Keep constants synchronized with firmware consumers and `fw_cfg_arch_key_name()`.

