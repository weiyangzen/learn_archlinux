# Research: sources/virtualization-containers/qemu/include/hw/pci-host/pnv_phb4_regs.h

Source group: `group-036409-2416e8edf19e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/pci-host/articia.h`
- **Purpose:** Minimal type-ID header for Mai Logic Articia S emulation objects.
- **Important symbols/config:** `TYPE_ARTICIA`, `TYPE_ARTICIA_PCI_HOST`, `TYPE_ARTICIA_PCI_BRIDGE`.
- **Dependencies:** None beyond normal QEMU object/type registration usage in C sources.
- **Integration role:** Centralizes QOM type-name strings so device/bridge code can register and instantiate consistently.
- **Risks:** No structural declarations here; behavioral understanding requires corresponding `.c` files.
- **Study notes:** Treat as naming glue, not functional logic.

## `sources/virtualization-containers/qemu/include/hw/pci-host/aspeed_pcie.h`
- **Purpose:** Full public state/class definitions for ASPEED PCIe RC, config bridge, PHY, and root port (AST2600/AST2700-oriented).
- **Important symbols/config:** `AspeedPCIERcState`, `AspeedPCIECfgState/Class`, `AspeedPCIEPhyState/Class`, `AspeedPCIECfgTxDesc`, `TYPE_ASPEED_*` constants; class knobs like `rc_msi_addr`, `rc_rp_addr`, `nr_regs`, `rc_has_rd`.
- **Dependencies:** `SysBusDevice`, `PCIExpressHost`, `PCIESlot`, `MemoryRegion`, `AddressSpace`, QOM macros.
- **Integration role:** Models host bridge pipeline: AHB<->PCIe config bridge + RC windows (MMIO/IO/MSI/DRAM aliasing) + PHY MMIO block.
- **Risks:** Register-map/class polymorphism (`reg_map`, `reg_ops`) can diverge across variants; memory-window and MSI address setup errors can break guest enumeration/interrupts.
- **Study notes:** Follow how `rc_regs` maps logical fields to SoC-specific register layouts and where `tlpn_fifo` is consumed.

## `sources/virtualization-containers/qemu/include/hw/pci-host/astro.h`
- **Purpose:** HP PA-RISC Astro/Ike/Elroy host bridge model interface and state.
- **Important symbols/config:** `AstroState`, `ElroyState`, constants like `ELROY_NUM`, `ELROY_IRQS`, distributed LMMIO/IOS base ranges, `ROPES_PER_IOC`.
- **Dependencies:** `PCIHostState`, `MemoryRegion`, `IOMMUMemoryRegion`, `AddressSpace`.
- **Integration role:** Astro is top-level IOC with IOMMU and distributed MMIO; multiple Elroy sub-bridges expose PCI buses and IOSAPIC-like IRQ structures.
- **Risks:** Complex address translation (`lmmio/gmmio`, direct ranges, aliases) and multi-bridge coordination increase mismatch risk with firmware/kernel expectations.
- **Study notes:** Map Astro IOC register arrays and Elroy per-HPA behavior against PA-RISC machine init code.

## `sources/virtualization-containers/qemu/include/hw/pci-host/bonito.h`
- **Purpose:** Type declaration for Bonito64 north bridge host object.
- **Important symbols/config:** `TYPE_BONITO_PCI_HOST_BRIDGE`, `BonitoState` declaration via QOM macro.
- **Dependencies:** QOM (`qom/object.h`).
- **Integration role:** Provides object identity used by Loongson/MIPS machine code.
- **Risks:** Header is intentionally minimal; all behavior hidden elsewhere.
- **Study notes:** Use this as entry point to locate Bonito implementation and board wiring.

## `sources/virtualization-containers/qemu/include/hw/pci-host/designware.h`
- **Purpose:** Generic Synopsys DesignWare PCIe IP model types/state.
- **Important symbols/config:** Host/root/root-bus types; `DesignwarePCIEViewport` (inbound/outbound ATU), `DesignwarePCIEMSI` and MSI bank structs; viewport count constants.
- **Dependencies:** `SysBusDevice`, `PCIBridge`, `PCIHostState`, `MemoryRegion`, QOM.
- **Integration role:** Reusable PCIe host core for SoCs using DesignWare controller logic.
- **Risks:** ATU window correctness (`base/target/limit/cr[]`) is critical; MSI banking currently fixed at `DESIGNWARE_PCIE_NUM_MSI_BANKS=1` in this header.
- **Study notes:** Track register handlers that select `atu_viewport` and program `viewports[][]`.

## `sources/virtualization-containers/qemu/include/hw/pci-host/dino.h`
- **Purpose:** HP PA-RISC Dino PCI chipset model definitions, register offsets, IRQ lines, and state.
- **Important symbols/config:** Large register offset map (`DINO_*`), IRQ constants/masks, `reg800_keep_bits[]`, `DinoState` fields for config/IRR/IMR and bus-mastering aliases.
- **Dependencies:** `PCIHostState`, `MemoryRegion`, `AddressSpace`, IRQ framework.
- **Integration role:** Emulates Dino control path, PCI config/data windows, interrupt routing, and DMA/bus-master translation slices.
- **Risks:** Many architected/partially implemented bits; RO/WO/RWC semantics and kept-bit masking are easy regression points.
- **Study notes:** Validate behavior against cited Dino docs and errata; inspect how `reg800_keep_bits` is enforced in writes.

## `sources/virtualization-containers/qemu/include/hw/pci-host/fsl_imx8m_phy.h`
- **Purpose:** Simple i.MX8 PCIe PHY MMIO device model interface.
- **Important symbols/config:** `TYPE_FSL_IMX8M_PCIE_PHY`, fixed data aperture `FSL_IMX8M_PCIE_PHY_DATA_SIZE` (0x800), byte-array-backed register storage.
- **Dependencies:** `SysBusDevice`, `MemoryRegion`, QOM.
- **Integration role:** Companion block for i.MX8 PCIe host models requiring PHY register presence.
- **Risks:** Raw byte-array model may omit side effects unless implemented in accessors.
- **Study notes:** Check which PHY registers are functionally decoded vs passthrough storage in `.c`.

## `sources/virtualization-containers/qemu/include/hw/pci-host/gpex.h`
- **Purpose:** Generic PCIe host bridge model used across multiple machines.
- **Important symbols/config:** `GPEXHost`, `GPEXRootState`, `GPEXConfig` (ECAM/MMIO32/MMIO64/PIO/IRQ/native-hotplug/config-preserve), property keys `x-*`.
- **Dependencies:** `PCIExpressHost`, `PCIDevice`, `SysBusDevice`, AML/ACPI hooks, memory map types.
- **Integration role:** Supplies configurable host bridge + ACPI DSDT generation helpers for guest discoverability.
- **Risks:** Mismatch between runtime map (`gpex_cfg`) and ACPI tables can cause guest resource failures.
- **Study notes:** Follow callsites of `acpi_dsdt_add_gpex*` and `gpex_set_irq_num`.

## `sources/virtualization-containers/qemu/include/hw/pci-host/grackle.h`
- **Purpose:** OldWorld PowerMac Grackle PCI host state definition.
- **Important symbols/config:** `GrackleState` with OFW config addr latch, 4 IRQs, MMIO/hole/IO regions.
- **Dependencies:** `PCIHostState`, memory/IRQ primitives.
- **Integration role:** Core PCI host for Heathrow-era PPC machine models.
- **Risks:** Legacy OFW config mechanism and sparse resource windows are compatibility-sensitive.
- **Study notes:** Compare with UniNorth for evolution of Mac PCI host behavior.

## `sources/virtualization-containers/qemu/include/hw/pci-host/i440fx.h`
- **Purpose:** i440FX north bridge device declarations and PAM/SMRAM state embedding.
- **Important symbols/config:** `PCII440FXState`, `I440FX_HOST_PROP_PCI_TYPE`, `TYPE_I440FX_*`, `pam_regions`, `smram_region/smram/low_smram`.
- **Dependencies:** `PCIDevice`, `pam.h`, memory regions, QOM.
- **Integration role:** Classic PC chipset host-side memory-attribute and SMRAM management.
- **Risks:** PAM/SMRAM mapping errors directly affect BIOS shadowing and SMM behavior.
- **Study notes:** Read alongside `pam.h` and i440fx/q35 implementation differences.

## `sources/virtualization-containers/qemu/include/hw/pci-host/ls7a.h`
- **Purpose:** Placeholder include hub for LS7A-related host code (no types/functions in this file).
- **Important symbols/config:** None defined locally.
- **Dependencies:** pulls `pam.h`, units/range helpers, QOM.
- **Integration role:** Likely shared include anchor for LS7A source modules.
- **Risks:** Misleading header comment (`QEMU LoongArch CPU`) vs pci-host path may confuse navigation.
- **Study notes:** Jump to LS7A `.c` users to find real interfaces.

## `sources/virtualization-containers/qemu/include/hw/pci-host/mv64361.h`
- **Purpose:** Minimal API for MV64361 host bridge access.
- **Important symbols/config:** `TYPE_MV64361`; function `mv64361_get_pci_bus(DeviceState *dev, int n)`.
- **Dependencies:** Requires `DeviceState`/`PCIBus` types from includers.
- **Integration role:** Provides accessor to retrieve one of potentially multiple PCI buses from the device.
- **Risks:** No contract details on valid `n`; callers must match implementation assumptions.
- **Study notes:** Inspect implementation for bus index bounds and null-return behavior.

## `sources/virtualization-containers/qemu/include/hw/pci-host/pam.h`
- **Purpose:** Shared PAM/SMRAM abstractions for x86 legacy memory attribute mapping.
- **Important symbols/config:** Address constants (`SMRAM_*`, `PAM_*`), attribute bits (`PAM_ATTR_*`, `SMRAM_*`), `PAMMemoryRegion`, APIs `init_pam()` and `pam_update()`.
- **Dependencies:** `MemoryRegion`/Object memory subsystem.
- **Integration role:** Common utility consumed by i440fx/q35-like chipsets to emulate BIOS shadowing and SMM-visible ranges.
- **Risks:** Incorrect PAM index/value handling can silently remap ROM/RAM permissions.
- **Study notes:** Verify each chipset’s PAM register decoding matches `PAM_REGIONS_COUNT=13` and segment sizing.

## `sources/virtualization-containers/qemu/include/hw/pci-host/pnv_phb3.h`
- **Purpose:** POWER8 PowerNV PHB3 model: structures for host bridge, MSI source, PBCQ, DMA spaces, and APIs.
- **Important symbols/config:** `PnvPHB3`, `Phb3MsiState`, `PnvPBCQState`, `PnvPhb3DMASpace`; capacities like `PHB3_MAX_MSI`, `PNV_PHB3_NUM_PE`, `PNV_PHB3_NUM_M64`.
- **Dependencies:** XICS (`ICSState`), PCI host/base `PnvPHB`, QLIST, IOMMU/memory spaces.
- **Integration role:** Implements PowerNV PCIe root complex with IODA2 tables, interrupt routing (LSI/MSI), DMA isolation, and XSCOM/MMIO windows.
- **Risks:** High complexity in PE assignment + DMA space caching + MSI table handling; stale `pe_num` cache or region remap bugs can misroute DMA/IRQs.
- **Study notes:** Trace lifecycle of `dma_spaces` and IODA table updates against reg writes.

## `sources/virtualization-containers/qemu/include/hw/pci-host/pnv_phb3_regs.h`
- **Purpose:** Register/bitfield specification header for PHB3/PBCQ/IODA2 emulation.
- **Important symbols/config:** Extensive `PHB_*`, `PBCQ_*`, `IODA2_*` offsets/masks; includes error/FIR/UTL/PCIe-stack and PEST semantics.
- **Dependencies:** Bit macros from `qemu/host-utils.h` (`PPC_BIT*`).
- **Integration role:** Canonical constants used by PHB3 register read/write paths and error/interrupt logic.
- **Risks:** Dense macro set with overlapping bit meanings in different contexts; wrong mask width/shift causes subtle architectural divergence.
- **Study notes:** Cross-check with POWER8 PHB docs when touching decode logic; keep table ID usage (`IODA2_TBL_*`) consistent.

## `sources/virtualization-containers/qemu/include/hw/pci-host/pnv_phb4.h`
- **Purpose:** POWER9/POWER10 PowerNV PHB4/PHB5 and PEC model public structures and APIs.
- **Important symbols/config:** `PnvPHB4`, `PnvPhb4PecState/Class`, DMA space wrapper, root bus type, scale constants (`MAX_INTs`, `MAX_PEs`, windows), version/device IDs.
- **Dependencies:** `pnv_phb.h`, `pnv.h`, nest pervasive control, XIVE interrupt source, PCI bus.
- **Integration role:** Models split architecture: PEC global/per-stack control + per-PHB resources, IODA3 tables, XIVE-backed interrupts.
- **Risks:** Geometry-dependent behavior (`big_phb`, variable PHBs/PEC) and multi-window MMIO mapping can desync with firmware topology.
- **Study notes:** Follow `pnv_pec_add_phb()` and class callbacks (`xscom_*_base`, compat strings) for POWER9 vs POWER10 variants.

## `sources/virtualization-containers/qemu/include/hw/pci-host/pnv_phb4_regs.h`
- **Purpose:** Register and bitfield map for PHB4/PHB5/PEC and IODA3.
- **Important symbols/config:** `PEC_*` global/per-stack XSCOM registers, PHB SCOM indirection regs, large `PHB_*` MMIO map, `IODA3_*` table/mask definitions.
- **Dependencies:** Relies on `PPC_BIT/PPC_BITMASK` macros from broader include context.
- **Integration role:** Shared source of truth for PHB4 decode logic, error handling, link state, interrupt and translation table programming.
- **Risks:** Similar-named fields across PHB3/PHB4 differ in bit positions; copy/paste mistakes across generations are likely.
- **Study notes:** Keep generation-specific semantics explicit (comments mark P10/DD1 specifics); verify LTSSM/link bits when debugging bring-up.

## `sources/virtualization-containers/qemu/include/hw/pci-host/ppc4xx.h`
- **Purpose:** Type-name constants for PPC4xx family PCI/PCI-X/PCIe hosts.
- **Important symbols/config:** `TYPE_PPC4xx_HOST_BRIDGE`, `TYPE_PPC4xx_PCI_HOST`, `TYPE_PPC440_PCIX_HOST`, `TYPE_PPC460EX_PCIE_HOST`.
- **Dependencies:** None in-header.
- **Integration role:** QOM naming anchor for model registration and machine composition.
- **Risks:** Header-only naming; functional behavior is external.
- **Study notes:** Use to locate corresponding source files for each SoC variant.

## `sources/virtualization-containers/qemu/include/hw/pci-host/ppce500.h`
- **Purpose:** IRQ swizzle helper for e500 PCI slot interrupt mapping.
- **Important symbols/config:** `ppce500_pci_map_irq_slot(int devno, int irq_num)` returns `(devno + irq_num) % 4`.
- **Dependencies:** None.
- **Integration role:** Encodes standard rotating INTx mapping across slots.
- **Risks:** Assumes 4-line INTx scheme; unsuitable for controllers with different wiring.
- **Study notes:** Verify caller passes normalized slot/device numbers.

## `sources/virtualization-containers/qemu/include/hw/pci-host/q35.h`
- **Purpose:** Core declarations/constants for Q35 host (`Q35PCIHost`) and MCH device (`MCHPCIState`), including PAM/SMRAM/TSEG/PCIe BAR config.
- **Important symbols/config:** Rich config-register map (`MCH_HOST_BRIDGE_*`), `Q35_MASK`, `MCHPCIState` memory-window and SMM fields, pseudo BDF constants for platform IOAPIC.
- **Dependencies:** `PCIExpressHost`, `PCIDevice`, `pam.h`, memory/range helpers, QOM.
- **Integration role:** Defines chipset state used to emulate modern x86 memory map, ECAM placement, PCI holes, and SMM-protected regions.
- **Risks:** Security/compat-sensitive SMM fields (`SMRAM`, `ESMRAMC`, SMBASEx) and hole sizing (`below_4g`, `above_4g`, `pci_hole64`) must stay coherent with firmware.
- **Study notes:** Compare register write masks/defaults with actual write handlers; many constants encode guest-visible chipset contract.

## `sources/virtualization-containers/qemu/include/hw/pci-host/remote.h`
- **Purpose:** Host bridge wrapper for “remote device” PCIe hosting.
- **Important symbols/config:** `RemotePCIHost` with pointers to PCI mem/system IO/system mem regions.
- **Dependencies:** `PCIExpressHost`, `MemoryRegion`.
- **Integration role:** Connects remote-backed PCI hierarchy into local address spaces.
- **Risks:** Pointer-owned regions imply lifetime/ownership coupling with external setup code.
- **Study notes:** Inspect machine/device init for who assigns `mr_*` and whether null checks exist.

## `sources/virtualization-containers/qemu/include/hw/pci-host/sabre.h`
- **Purpose:** Sun4u Sabre PCI host and companion PCI device state declarations.
- **Important symbols/config:** `SabreState` fields for config/MMIO/IO regions, interrupt maps (`pci_irq_map`, `obio_irq_map`), dual bridges (`bridgeA/B`), IOMMU pointer; OBIO IRQ constants.
- **Dependencies:** PCI host/device, sun4u IOMMU (`sun4u_iommu.h`), QOM.
- **Integration role:** Bridges SPARC OBIO and PCI interrupt domains and hosts two downstream PCI bridges.
- **Risks:** Multiple IRQ map arrays and reset bookkeeping can drift from hardware wiring assumptions.
- **Study notes:** Trace how `pci_control[]` and `irq_request` interact with interrupt delivery.

## `sources/virtualization-containers/qemu/include/hw/pci-host/spapr.h`
- **Purpose:** pSeries (sPAPR) PCI host bridge interface: PHB state, DMA windows, MSI/LSI tables, RTAS/DT helpers, VFIO EEH hooks.
- **Important symbols/config:** `SpaprPhbState`, window constants (`SPAPR_PCI_BASE/LIMIT`, MEM32/64 sizes), `SPAPR_PCI_DMA_MAX_WINDOWS`, helper APIs (`spapr_dt_phb`, `spapr_pci_find_*`, `spapr_phb_dma_reset`).
- **Dependencies:** sPAPR machine types, PCI core, XICS, QOM, GLib hash table.
- **Integration role:** Central abstraction for guest-visible PHBs in Power pseries machines, including firmware device-tree population and dynamic DMA windowing.
- **Risks:** Migration compatibility fields and conditional VFIO paths (`CONFIG_LINUX`) can create behavior differences across builds.
- **Study notes:** Check `ddw_enabled` flow; `spapr_phb_windows_supported()` gates 1 vs 2 DMA windows.

## `sources/virtualization-containers/qemu/include/hw/pci-host/uninorth.h`
- **Purpose:** UniNorth/U3 Apple PCI host declarations for Mac99+ machines.
- **Important symbols/config:** Multiple host type strings (PCI/AGP/internal/U3 AGP), `UNINHostState` with OFW addr + IRQ + MMIO/IO regions, `UNINState` sysbus wrapper.
- **Dependencies:** `PCIHostState`, `SysBusDevice`, QOM.
- **Integration role:** Supplies distinct but structurally similar Apple host bridge variants via shared state type.
- **Risks:** Multiple `DECLARE_INSTANCE_CHECKER` on same struct require careful type use/casting in implementations.
- **Study notes:** Compare with Grackle for shared fields and board-specific differences.

## `sources/virtualization-containers/qemu/include/hw/pci-host/xilinx-pcie.h`
- **Purpose:** Xilinx PCIe host controller model interface.
- **Important symbols/config:** `XilinxPCIEHost`, `XilinxPCIERoot`, link/config/MMIO base+size fields, interrupt FIFO (`intr_fifo[16]` + read/write indices), `rpscr`.
- **Dependencies:** `PCIExpressHost`, `PCIBridge`, `SysBusDevice`, memory/IRQ/QOM.
- **Integration role:** Implements root complex + interrupt funneling for Xilinx SoC PCIe environments.
- **Risks:** FIFO management (`intr_fifo_r/w`) and mask/state registers are typical bug points for interrupt loss/duplication.
- **Study notes:** Validate link-up gating and bus numbering interactions during enumeration.

