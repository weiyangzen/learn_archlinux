# Research: sources/virtualization-containers/qemu/hw/pci-host/fsl_imx8m_phy.c

Source group: `group-036301-2aab70c12b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/Kconfig`
- Purpose: Declares build-time feature flags for PCI host bridge models in `hw/pci-host`.
- Important symbols/configuration: `PCI_I440FX`, `PCI_EXPRESS_Q35`, `PCI_EXPRESS_ASPEED`, `PCI_EXPRESS_DESIGNWARE`, `GRACKLE_PCI`, `ARTICIA`, `DINO`, `ASTRO`, `GT64120`, `PCI_BONITO`; many `select PCI`/`select PCI_EXPRESS`; `PAM` is a shared helper config selected by i440fx/q35.
- Dependencies: Uses Kconfig dependency/select semantics (`depends on`, `select`, `imply`), e.g. `XEN_IGD_PASSTHROUGH` depends on `XEN && PCI_I440FX`.
- Integration role: Controls which source files are compiled and which chipset families exist for specific machine targets.
- Risks: Overuse of `select` can force symbols unexpectedly; subtle dependency chains (`PAM`, `MSI_NONBROKEN`, `I8259`) can enable partial stacks unintentionally.
- Study notes: Cross-check with `meson.build` to map each symbol to concrete `.c` files.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/articia.c`
- Purpose: Minimal emulation of Mai Logic Articia S host bridge for AmigaOne.
- Important symbols/configuration: `ArticiaState`, `ArticiaHostState`; MMIO handlers `articia_reg_*`; GPIO/I2C bridge via `bitbang_i2c`; IRQ routing via `amigaone_pcihost_bus0_map_irq`; types `TYPE_ARTICIA`, `TYPE_ARTICIA_PCI_HOST`, `TYPE_ARTICIA_PCI_BRIDGE`.
- Dependencies: QEMU PCI host core, memory regions, global `isa_pic` for IRQ acknowledge, bitbang I2C bus.
- Integration role: Creates root PCI bus, host bridge device functions, and exposes CPU-side register space + PCI mem/io windows.
- Risks: Emulation is intentionally incomplete (“minimal”); several register accesses log `LOG_UNIMP`; GPIO/I2C semantics are partly guessed; config-data write path offset handling differs from read path and deserves verification.
- Study notes: Read with `hw/pci-host/articia.h` and AmigaOne machine wiring to confirm BAR/register expectations.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/aspeed_pcie.c`
- Purpose: ASPEED PCIe host stack covering root port, root complex, config bridge (H2X), and PHY for AST2600/AST2700.
- Important symbols/configuration: `AspeedPCIERcState`, `AspeedPCIECfgState`, `AspeedPCIEPhyState`; register-field definitions (`REG32/FIELD`); per-SoC regmaps (`aspeed_regmap`, `aspeed_2700_regmap`); MSI window + DRAM alias IOMMU view; types `TYPE_ASPEED_PCIE_RC`, `TYPE_ASPEED_PCIE_CFG`, `TYPE_ASPEED_2700_PCIE_CFG`, `TYPE_ASPEED_PCIE_PHY`.
- Dependencies: PCIe host/port framework, MSI subsystem, sysbus MMIO/IRQ, tracepoints, QOM child devices.
- Integration role: Emulates host-side config transactions and interrupt signaling so firmware/guest can enumerate and use ASPEED PCIe endpoints.
- Risks: Heavy register emulation assumptions; multiple `assert()`s can terminate on unexpected guest input; TODO-level behavior in status/clear paths can diverge from silicon; cross-RC MSI isolation is custom and critical.
- Study notes: Track the config transaction path (`*_cfg_write` -> `aspeed_pcie_cfg_readwrite`) and compare AST2600 vs AST2700 fire/descriptor formats.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/astro.c`
- Purpose: HPPA Astro SBA + Elroy LBA emulation with IOSAPIC-like interrupt handling and IOMMU translation.
- Important symbols/configuration: `AstroState`, `ElroyState`; translation in `astro_translate_iommu`; dynamic mapping helpers `adjust_LMMIO_mapping`, `adjust_GMMIO_mapping`, `adjust_LMMIO_DIRECT_mapping`; IRQ path `elroy_set_irq`; VMState for both Astro/Elroy.
- Dependencies: HPPA memory model (`hppa_abs_to_phys_pa2_w0`), PCI host APIs, system memory mapping ops, migration state, trace.
- Integration role: Provides the chipset backbone for PA2.0 machines, including multiple Elroy PCI buses and CPU<->PCI window routing.
- Risks: Known TODOs (`flush iommu` not implemented); many undocumented/placeholder registers; only first Elroy bus is effectively user-expandable; mapping logic is complex and sensitive to register ordering.
- Study notes: Validate rope routing (`elroy_rope_nr`) and IOSAPIC swizzle macros against PA-RISC docs when debugging interrupt delivery.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/bonito.c`
- Purpose: Emulates Bonito north bridge used by Loongson/Fuloong systems, including host/southbridge PCI config translation and IRQ steering.
- Important symbols/configuration: `BonitoState`, `PCIBonitoState`; register array `regs[]`; `bonito_sbridge_pciaddr` translation from IDSEL/function/register fields; IRQ routing in `pci_bonito_map_irq`; reset behavior in `bonito_reset_hold`.
- Dependencies: MIPS board integration, PCI host core, system reset API, unimplemented-device stubs.
- Integration role: Maps Bonito MMIO/config windows into system address space and bridges CPU accesses to PCI config/io/memory spaces.
- Risks: Some error paths call `exit(1)` on malformed config addressing; many hardware blocks are register-only stubs (LDMA/COP behavior minimal); interrupt behavior relies on board-specific slot conventions.
- Study notes: Follow how `BONITO_PCIMAP_CFG` influences config cycles before changing device enumeration behavior.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/designware.c`
- Purpose: Generic Synopsys Designware PCIe host + root-port emulation with iATU and MSI support.
- Important symbols/configuration: `DesignwarePCIEHost`, `DesignwarePCIERoot`, `DesignwarePCIEViewport`; registers around MSI and ATU (`0x820..0x91C`); outbound/inbound viewport reconfiguration in `designware_pcie_update_viewport`.
- Dependencies: PCIe bridge/port framework, MSI framework, MemoryRegion aliasing, VMState migration structures.
- Integration role: Exposes a reusable PCIe controller model for SoCs using Designware IP, including config-space windows and DMA-visible address-space shaping.
- Risks: MSI read path intentionally unimplemented; viewport transitions can be tricky (MEM vs CFG aliases); comments note edge behavior when inbound window 0 is later reconfigured.
- Study notes: Trace root config write handlers for ATU programming to understand guest driver expectations.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/dino.c`
- Purpose: HPPA Dino PCI chipset emulation with interrupt controller registers and selective CPU->PCI forwarding.
- Important symbols/configuration: `DinoState`; forwarding logic `gsc_to_pci_forwarding`; register validity gate `dino_chip_mem_valid`; bus-master address space assembly (`bm_as` aliases).
- Dependencies: PCI host APIs, HPPA machine memory-as link property, big-endian MMIO behavior, migration VMState.
- Integration role: Acts as the host bridge and interrupt front-end for B160L-class HPPA systems.
- Risks: Forwarding and control register combinations are easy to misconfigure; several semantics rely on side effects (IPR read-clear); mixed endian/config access details are subtle.
- Study notes: Confirm `memory-as` link wiring in machine code; without it, bus-master view is incomplete.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/fsl_imx8m_phy.c`
- Purpose: Minimal i.MX8M PCIe PHY register block emulation.
- Important symbols/configuration: `FslImx8mPciePhyState`; byte array-backed MMIO; `CMN_REG075` always reports `ANA_PLL_LOCK_DONE|ANA_PLL_AFC_DONE`.
- Dependencies: SysBus MMIO, resettable framework, VMState for migration.
- Integration role: Supplies PHY-side “ready/locked” register behavior expected by i.MX8M PCIe host init flows.
- Risks: Very simplified model; no timing/state machine for PLL or analog behavior, so software that depends on fine-grained PHY transitions is not modeled.
- Study notes: Pair with i.MX8M PCIe controller model to see which registers are actually consumed.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/gpex-acpi.c`
- Purpose: Builds ACPI AML objects for GPEX host bridges and optional PXB/CXL root bridges.
- Important symbols/configuration: `acpi_dsdt_add_pci_route_table`, `_DSM` builder (`build_pci_host_bridge_dsm_method`), `_OSC` hookup, PCI0 and per-root `_CRS` construction.
- Dependencies: ACPI AML builders, PCI ACPI helpers, CXL ACPI helpers, GPEX config struct.
- Integration role: Provides firmware tables so OS can discover ECAM, bus windows, interrupt routing, and host bridge capabilities.
- Risks: Resource range slicing is complex and can regress if mmio/pio ranges overlap incorrectly; behavior differs for CXL vs non-CXL roots.
- Study notes: Validate generated AML against guest ACPI dump when changing bus topology or `preserve_config`.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/gpex.c`
- Purpose: Generic PCIe host bridge device used widely (especially ARM `virt`) with configurable windows and IRQ routing.
- Important symbols/configuration: `GPEXHost`, `GPEXRootState`; properties for ECAM/PIO/MMIO ranges and `num-irqs`; optional `allow-unmapped-accesses`; route function `gpex_route_intx_pin_to_irq`.
- Dependencies: PCIe host bridge core, sysbus MMIO/IRQ, VMState for root function.
- Integration role: Instantiates root bus, root device (D0:F0), and exposes memory/io windows with optional “read as -1 / ignore writes” compatibility behavior.
- Risks: Incorrect IRQ-number mapping (`gpex_set_irq_num`) disables INTx routes; relaxed unmapped access mode can hide integration bugs.
- Study notes: Compare with `gpex-acpi.c` to keep runtime ranges and ACPI-described ranges consistent.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/grackle.c`
- Purpose: Emulates Grackle (MPC106) PCI host bridge for OldWorld PowerMac.
- Important symbols/configuration: `GrackleState`; root bus setup in `grackle_realize`; OFW unit-address property `ofw-addr`; simple onboard PCI function type `"grackle"`.
- Dependencies: PCI host core, sysbus MMIO exposure, OpenFirmware integration hooks.
- Integration role: Supplies PCI host + config/data windows + mapped PCI hole for legacy PPC machine models.
- Risks: Sparse emulation (mostly routing/windows); IRQ mapping is heuristic (“agrees with OHW”) rather than validated hardware behavior.
- Study notes: Review with machine code using `TYPE_GRACKLE_PCI_HOST_BRIDGE` to understand expected OpenFirmware paths.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/gt64120.c`
- Purpose: Emulates Marvell GT-64120 system controller/PCI host with extensive register map and dynamic decode windows.
- Important symbols/configuration: `GT64120State`; huge `regs[]`; remap handlers `gt64120_isd_mapping`, `gt64120_pci_mapping`; custom PCI config-data byte swap logic (`bswap()` + `gt64120_pci_data_ops`); reset seeds many Malta-like defaults.
- Dependencies: PCI host core, i8259 IRQ ack (`pic_read_irq`), empty-slot helper, migration post-load remap restore.
- Integration role: Provides chipset-level CPU<->PCI decode, config access, and partial interrupt behavior for MIPS Malta-like setups.
- Risks: Many registers are accepted/ignored or unimplemented; reserved-space clipping is hardcoded for Malta and can be wrong for other boards; endianness/byteswap rules are subtle and guest-visible.
- Study notes: If debugging mapping bugs, inspect low/high decode pairs and remap registers together; post-load remap replay is critical.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/i440fx.c`
- Purpose: Classic Intel i440FX host bridge + PIIX-era memory mapping behavior for x86 PC machines.
- Important symbols/configuration: `I440FXState`, `PCII440FXState`; PAM/SMRAM control (`I440FX_PAM`, `I440FX_SMRAM`); PCI hole properties (`pci-hole-start/end`, `pci-hole64-*`); `x-pci-hole64-fix`.
- Dependencies: x86 PC helpers (`pc_pci_as_mapping_init`, `pc_pci_hole64_start`), PCI host core, migration hooks, machine links for RAM/PCI/system/IO memory.
- Integration role: Central host bridge for pc-i440fx machine family; sets legacy config ports 0xCF8/0xCFC and firmware-visible memory hole semantics.
- Risks: Legacy compatibility knobs can surprise modern configs (`x-pci-hole64-fix`); PAM/SMRAM mapping changes affect SMM/firmware behavior; assumes proper machine-side memory links before realize.
- Study notes: Trace `i440fx_update_memory_mappings()` when BIOS shadowing or SMRAM visibility issues appear.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/meson.build`
- Purpose: Build-system source selection for PCI host implementations.
- Important symbols/configuration: `pci_ss.add(when: 'CONFIG_*', if_true: files(...))`; ACPI conditional for `gpex-acpi.c`; HPPA split between `specific_ss` and `pci_ss`; final `system_ss.add_all(when: 'CONFIG_PCI', if_true: pci_ss)`.
- Dependencies: Kconfig-produced `CONFIG_*` symbols and Meson source sets.
- Integration role: Ensures only enabled host bridge models compile and link into the target system binary.
- Risks: Misalignment with Kconfig symbols leads to dead config options or missing source compilation paths.
- Study notes: Keep this file synchronized with `Kconfig` when adding/removing host models.

## FILE: `sources/virtualization-containers/qemu/hw/pci-host/mv64361.c`
- Purpose: Emulates Marvell MV64361 system controller with two PCI host bridges and CPU window/interrupt fabric.
- Important symbols/configuration: `MV64361State`, `MV64361PCIState`; per-PCI host child devices (`TYPE_MV64361_PCI`); dynamic CPU window mapping in `set_mem_windows`; register MMIO handlers `mv64361_read/write`; GPP interrupt aggregation.
- Dependencies: PCI host core, sysbus, i8259 interrupt ack path, board address-space mapping.
- Integration role: Provides Pegasos II-style chipset services: PCI config windows, remap registers, IRQ cause/mask, and CPU-visible internal register block.
- Risks: Large register surface with many partial/unimplemented behaviors; data-swap bits only warned, not fully modeled; window enable/remap ordering errors can break memory maps.
- Study notes: Start with `set_mem_windows()` when tracking address decode bugs; it is the central map/unmap control point.

