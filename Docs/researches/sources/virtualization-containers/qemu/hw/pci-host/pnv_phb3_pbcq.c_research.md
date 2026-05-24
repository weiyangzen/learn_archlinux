# Research: sources/virtualization-containers/qemu/hw/pci-host/pnv_phb3_pbcq.c

Source group: `group-036302-f4ba6477e436`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/pci-host/mv643xx.h`
- **Purpose:** Static register map header for Marvell MV64340/MV64xxx host bridge/SoC blocks (CPU, SDRAM, PCI0/1, DMA, I2O, Ethernet, GPIO, interrupts, etc.).
- **Important symbols/config:** Hundreds of `#define` offsets; includes window BAR/size regs, remap regs, IODA-like tables, PCI config-space offsets, and per-port/per-channel macros (e.g. `MV64340_MPSC_*`, `MV64340_SDMA_*`).
- **Dependencies:** Pure preprocessor constants; consumed by C code implementing MMIO/XSCOM/register emulation.
- **Integration role:** Source of truth for address decoding and register dispatch in MV643xx-related device models.
- **Risks:** Dense manual constants increase typo/collision risk; mixed hex style (`0X...`/`0x...`), repeated-looking offsets in some groups should be cross-checked with datasheet.
- **Study notes:** Best read by functional blocks (address windows, PCI decode/control, DMA, interrupts) and compare against runtime register handlers.

### `sources/virtualization-containers/qemu/hw/pci-host/pam.c`
- **Purpose:** Implements PAM/SMRAM memory alias switching logic.
- **Important symbols/config:** `init_pam()`, `pam_update()`, `PAMMemoryRegion.alias[4]`, nibble decode via `PAM_ATTR_MASK`.
- **Dependencies:** QEMU `MemoryRegion` API (`memory_region_init_alias`, `set_enabled`, overlap mapping, transaction begin/commit).
- **Integration role:** Used by x86 chipset code to switch BIOS area visibility between RAM/ROM/PCI mappings.
- **Risks:** Comments admit simplification (`XXX` read/write distinction not fully modeled); incorrect PAM nibble use can expose wrong backing region.
- **Study notes:** Trace alias index semantics: `0/2` PCI-backed variants, `1` readonly ROM alias, `3` RAM.

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb.c`
- **Purpose:** Proxy PHB frontend for PowerNV; instantiates PHB3/PHB4/PHB5 backend and normalizes user-created device setup.
- **Important symbols/config:** `pnv_parent_fixup()`, `pnv_phb_user_device_init()`, `pnv_phb_realize()`, root-port class/reset hooks, `version`-based backend selection.
- **Dependencies:** QOM parenting, `qdev_set_parent_bus`, pnv chip/pec helpers, PCIe root-port framework.
- **Integration role:** Entry point type (`TYPE_PNV_PHB`) that bridges machine config/user `-device` flow to concrete PHB implementations.
- **Risks:** Reparenting/bus-parent ordering is fragile; version mismatches hit asserts; root-port reset path differs by version.
- **Study notes:** Follow user-creatable path (`!phb->chip && !phb->pec`) to understand dynamic topology repair.

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb.h`
- **Purpose:** Shared public definitions for proxy PHB and PHB root port types.
- **Important symbols/config:** `struct PnvPHB`, `TYPE_PNV_PHB`, `PnvPHBRootPort`, device IDs (`PNV_PHB3/4/5_DEVICE_ID`), `backend` pointer contract.
- **Dependencies:** PCIe host/port and PowerNV chip types.
- **Integration role:** ABI boundary between proxy (`pnv_phb.c`) and backend (`pnv_phb3.c`, `pnv_phb4.c`) code.
- **Risks:** `bus_path[8]` is tight; safe for current format but brittle if naming grows.
- **Study notes:** Keep this header in sync with backend property expectations (`index`, `chip-id`, `phb-base`, `chip`/`pec` links).

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb3.c`
- **Purpose:** POWER8 PHB3 model: config access, register emulation, IODA tables, DMA/IOMMU translation, MSI region plumbing, bus setup.
- **Important symbols/config:** `pnv_phb3_reg_{read,write}`, `pnv_phb3_ioda_{read,write}`, `pnv_phb3_translate_iommu`, `pnv_phb3_check_m32/m64`, `pnv_phb3_remap_irqs`, `PHB_*` register effects.
- **Dependencies:** PHB3 regs header, ICS/MSI subdevices, PBCQ object, PCI host core, system memory DMA APIs.
- **Integration role:** Core PHB3 behavior under `TYPE_PNV_PHB3`; called by proxy and PBCQ stack, exposes root bus + IOMMU to PCI devices.
- **Risks:** Many modeled shortcuts (`TODO`, “make SW happy” behavior), partial emulation of quiesce/multilevel tables, runtime map/unmap churn.
- **Study notes:** Start with register write switch side effects; then follow DMA path (`resolve_pe` → TVE/TCE walk) and interrupt remap logic.

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb3_msi.c`
- **Purpose:** PHB3 MSI/ICS implementation: IVE fetch/update, P/Q state handling, resend/reject, FFI trigger handling.
- **Important symbols/config:** `phb3_msi_try_send`, `pnv_phb3_msi_send`, `pnv_phb3_msi_update_config`, `phb3_msi_reject/resend`, IVT address derivation from `PHB_IVT_BAR`/`PHB_CONTROL`.
- **Dependencies:** ICS framework, DMA memory access to IVE table, PHB3 register space.
- **Integration role:** Interrupt delivery backend for PHB3 MSI/MSI-X traffic and ICS state machine.
- **Risks:** Relies on guest-managed IVE memory correctness; malformed IVEs logged and dropped; concurrency/retry semantics approximated.
- **Study notes:** Track P/Q/gen bit transitions; this is key to understanding why interrupts may queue, drop, or resend.

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb3_pbcq.c`
- **Purpose:** POWER8 PBCQ (Power Bus Common Queue) side of PHB3: XSCOM register blocks, BAR mapping, IRQ remap trigger points, DT emission.
- **Important symbols/config:** `pnv_pbcq_update_map`, `pnv_pbcq_{nest,pci,spci}_xscom_{read,write}`, default BAR calculation, `pnv_pbcq_dt_xscom`.
- **Dependencies:** PHB3 core (`pnv_phb3_*` calls), XSCOM infra, FDT/libfdt.
- **Integration role:** Hardware-facing control plane that maps MMIO/PHB windows and exposes chip-level control registers.
- **Risks:** Explicitly weak support for changing enabled BARs; remap-after-subregion-creation is acknowledged as problematic.
- **Study notes:** Understand two-step update (`unmap/update/map` + `pnv_phb3_update_regions`) to reason about window visibility.

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb4.c`
- **Purpose:** POWER9/POWER10 PHB4/PHB5 model: config and RC config emulation, IODA3 tables, MMIO window mapping, XIVE notifier path, DMA/IOMMU.
- **Important symbols/config:** `pnv_phb4_reg_{read,write}`, `pnv_phb4_check_mbt`, `pnv_phb4_ioda_*`, `pnv_phb4_translate_iommu`, `pnv_phb4_xive_notify_{ic,abt}`, `big_phb` sizing behavior.
- **Dependencies:** PHB4 regs/types, XIVE source/notifier, PEC integration, XSCOM regions, PCI host APIs.
- **Integration role:** Main backend for PHB versions 4/5 and stack-based PEC topology; handles interrupt injection model changes vs PHB3.
- **Risks:** Several TODO/approximation paths (e.g., reset, TCE/table coverage, PE/MSI assignment checks), complex register masking with side effects.
- **Study notes:** Compare against PHB3 to isolate generational differences: IODA3 shape, XIVE flow, RC config path, per-stack BAR logic.

### `sources/virtualization-containers/qemu/hw/pci-host/pnv_phb4_pec.c`
- **Purpose:** PEC container model for PHB4/PHB5 stacks; manages stack-to-PHB assignment, default PHB creation, XSCOM exposure, DT nodes.
- **Important symbols/config:** `pnv_pec_add_phb`, `pnv_pec_realize`, `pnv_pec_dt_xscom`, class hooks for P9/P10 base addresses and per-PEC PHB counts.
- **Dependencies:** PowerNV chip classes (`Pnv9Chip`, `Pnv10Chip`), PHB proxy type, pervasive chiplet device, XSCOM/FDT infra.
- **Integration role:** Topology orchestrator between chip and individual PHB instances; maps logical `phb_id` to physical PEC stack.
- **Risks:** Index mapping correctness is critical; wrong `num_phbs`/stack mapping breaks device tree and addressing.
- **Study notes:** Verify `pnv_phb4_pec_get_phb_id()` and reverse mapping logic together; they define all PHB placement semantics.

### `sources/virtualization-containers/qemu/hw/pci-host/ppc440_pcix.c`
- **Purpose:** IBM 440 PCI-X host controller emulation with outbound/inbound windows and config-space access quirks.
- **Important symbols/config:** `ppc440_pcix_update_pom/pim`, register handlers for `POM*`/`PIM*`, custom `pci_host_config_write` forcing config-enable bit.
- **Dependencies:** PPC4xx host headers, PCI host core, dynamic `MemoryRegion` alias mapping, tracing.
- **Integration role:** SoC PCI-X bridge providing IRQ routing, bus memory/IO containers, DMA/bus-master address space.
- **Risks:** Frequent region destroy/recreate on register writes; guest “garbage write” compatibility intentionally relaxes strict behavior.
- **Study notes:** Window enable bits (`sa & 1`) and size derivation are central to decode behavior; inspect reset defaults for inbound SA high bits.

### `sources/virtualization-containers/qemu/hw/pci-host/ppc4xx_pci.c`
- **Purpose:** Legacy 32-bit PCI host controller for PPC4xx (e.g., 440EP).
- **Important symbols/config:** PMM/PTM register storage only (`pmm[]`, `ptm[]`), IRQ slot mapping policy, VMState migration structs.
- **Dependencies:** PCI host/device core, vmstate migration, reset registration, tracing.
- **Integration role:** Simplified host bridge model with config/data windows and minimal internal register effects.
- **Risks:** Mapping registers are mostly passive state (translation effectively assumed), so software relying on strict HW side effects may diverge.
- **Study notes:** Good baseline model to compare against richer PPC440/e500 implementations; migration schema captures only PMM/PTM arrays.

### `sources/virtualization-containers/qemu/hw/pci-host/ppce500.c`
- **Purpose:** Freescale/NXP e500 PCI host controller with outbound/inbound window mapping, bridge device, and board-specific INTx routing.
- **Important symbols/config:** `e500_update_pow/piw`, `PPCE500_PCI_OW*`/`IW*` register blocks, `PIWAR_*` flags/size encoding, `first_slot` and `first_pin_irq` properties.
- **Dependencies:** PCI host/device core, vmstate, qdev properties, address-space aliasing for DMA.
- **Integration role:** Host-facing controller + PCI-facing bridge (`TYPE_PPC_E500_PCI_BRIDGE`) tying CCSR alias BAR and PCI bus setup together.
- **Risks:** Dynamic remap by register writes can be error-prone; outbound/inbound windows depend on guest-programmed enable/size correctness.
- **Study notes:** Follow the two address spaces (`busmem/pio` for PCI view, `bm` for DMA view) to understand CPU↔PCI translation paths.

