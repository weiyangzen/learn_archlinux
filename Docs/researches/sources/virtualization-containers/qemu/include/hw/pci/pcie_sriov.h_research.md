# Research: sources/virtualization-containers/qemu/include/hw/pci/pcie_sriov.h

Source group: `group-036407-c25ae980757e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/pci/msi.h`
- Purpose: Public API for legacy MSI capability lifecycle and message delivery on `PCIDevice`.
- Important symbols/config: `MSIMessage { address, data }`, `msi_init(...)` capability setup options (`offset`, `nr_vectors`, `msi64bit`, per-vector mask), `msi_nonbroken` global behavior flag, `QEMU_PCI_CAP_MSI` via `msi_present()`.
- Dependencies: `pci_device.h` (`PCIDevice`, capability bitmap, config space).
- Integration role: Device models call `msi_init`, route config writes through `msi_write_config`, and trigger interrupts via `msi_notify`/`msi_send_message`.
- Risks: Vector index misuse, inconsistent masking semantics, and forgetting `msi_reset`/`msi_uninit` can desync migration/reset behavior.
- Study notes: Compare with MSI-X API shape (`msix.h`) to understand when device should expose MSI vs MSI-X and how shared notifier paths are selected.

## `sources/virtualization-containers/qemu/include/hw/pci/msix.h`
- Purpose: API for MSI-X table/PBA setup, masking/pending control, notifier wiring, and migration hooks.
- Important symbols/config: `MSIX_CAP_LENGTH`, `msix_init(...)` with BAR/table/PBA placement, vector usage APIs (`msix_vector_use/unuse`), pending APIs, `vmstate_msix`, `VMSTATE_MSIX*` macros.
- Dependencies: `pci.h` (notifier typedefs, `PCIDevice`, migration types).
- Integration role: PCIe-capable devices with many vectors initialize table/PBA memory regions and expose runtime vector control to guests and interrupt backends.
- Risks: BAR overlap/misalignment mistakes, stale vector-use refcounts, missing notifier unset on teardown, migration incompatibility if `vmstate_msix` use is inconsistent.
- Study notes: Trace call flow among `msix_write_config`, `msix_notify`, and vector notifier callbacks to see IRQ remapping/affinity interactions.

## `sources/virtualization-containers/qemu/include/hw/pci/pci.h`
- Purpose: Core PCI framework contract: IDs/macros, bus/device APIs, config helpers, interrupt routing, DMA/IOMMU touchpoints, and capability plumbing.
- Important symbols/config: BDF helpers (`PCI_DEVFN`, `PCI_SBDF`), capability bits (`QEMU_PCI_CAP_*`), BAR constants, callback typedefs, `PCIIOMMUOps`, config accessor helpers (`pci_set_*`, `pci_*_test_and_*_mask`), device/bus creation APIs.
- Dependencies: Memory/DMA/IOMMU subsystems, ISA bridge inclusion, `pci_ids.h`, `pci_regs.h`.
- Integration role: Central include for most PCI device and bridge implementations; defines ABI-like internal interfaces used across host bridges, endpoints, and migration.
- Risks: Huge surface area; subtle bugs around config masking, endian helpers, IRQ routing, and IOMMU callbacks can cause guest-visible regressions.
- Study notes: Read alongside `pci_bus.h` + `pci_device.h`; treat this as “front door” API and map each device’s usage subset.

## `sources/virtualization-containers/qemu/include/hw/pci/pci_bridge.h`
- Purpose: Structures and APIs for PCI bridge devices (including PXB/CXL variants), secondary bus windows, and bridge hotplug/resource-reserve capabilities.
- Important symbols/config: `PCIBridge`, `PCIBridgeWindows`, `pci_bridge_update_mappings`, `pci_bridge_write_config`, Red Hat reserve capability structs (`PCIBridgeQemuCap`, `PCIResReserve`).
- Dependencies: `pci_device.h`, `pci_bus.h`, `cxl.h`, QOM.
- Integration role: Used by downstream/root-port style devices to instantiate secondary buses, forward address windows, and support firmware resource reservation.
- Risks: Incorrect base/limit programming can hide child devices or leak decode; VGA forwarding behavior is conditional and easy to mis-handle.
- Study notes: Focus on bridge window aliases and when mappings are refreshed after config writes.

## `sources/virtualization-containers/qemu/include/hw/pci/pci_bus.h`
- Purpose: Internal bus data structures/flags for PCI hierarchy management and IRQ aggregation.
- Important symbols/config: `PCIBus` fields (`devices[]`, `iommu_ops`, `slot_reserved_mask`, `irq_count`), bus flags (`ROOT`, `EXTENDED_CONFIG_SPACE`, `CXL`), inline flag checkers.
- Dependencies: `pci.h`.
- Integration role: Backing object for traversal/routing helpers declared in `pci.h`; host bridges and bridges populate it.
- Risks: Direct field access is discouraged; bypassing accessor APIs can break invariants and migration assumptions.
- Study notes: Understand how `devfn_min`, `slot_reserved_mask`, and `iommu_per_bus` affect topology and assignment logic.

## `sources/virtualization-containers/qemu/include/hw/pci/pci_device.h`
- Purpose: Full `PCIDevice`/`PCIDeviceClass` definitions plus PCI DMA helpers and migration macros.
- Important symbols/config: Class callbacks (`realize`, `config_read/write`, `exit`), config buffers (`config/cmask/wmask/w1cmask/used`), MSI/MSI-X state, PCIe state (`PCIExpressDevice exp`), DMA inline APIs, `VMSTATE_PCI_DEVICE*`.
- Dependencies: `pci.h`, `pcie.h`, `pcie_doe.h`, SPDM socket headers.
- Integration role: Base state every PCI model extends; ties config space, interrupt modes, capability offsets, and DMA behavior together.
- Risks: Inconsistent mask arrays or capability offsets can corrupt config emulation; mixed MSI/MSI-X notifier state bugs are common failure points.
- Study notes: For any target device, map which `PCIDevice` members it initializes vs inherited defaults.

## `sources/virtualization-containers/qemu/include/hw/pci/pci_host.h`
- Purpose: Common infrastructure for PCI host bridges exposing config `{address,data}` style access and host bridge object model.
- Important symbols/config: `PCIHostState` (`conf_mem`, `data_mem`, `mmcfg`, `config_reg`, `bypass_iommu`), `pci_host_config_{read,write}_common`, `pci_data_{read,write}`, memory region ops externs.
- Dependencies: SysBus/QOM, `PCIBus`.
- Integration role: Architecture-specific host controllers embed/extend this for guest config-space access paths.
- Risks: Address/length limit enforcement errors can leak invalid config accesses; `bypass_iommu` affects security/isolation semantics.
- Study notes: Pair with `pcie_host.h` to contrast legacy config-port model vs ECAM/MMCONFIG.

## `sources/virtualization-containers/qemu/include/hw/pci/pci_ids.h`
- Purpose: Canonical constant table for PCI class codes and selected vendor/device IDs used by emulated hardware.
- Important symbols/config: `PCI_CLASS_*`, `PCI_VENDOR_ID_*`, `PCI_DEVICE_ID_*`.
- Dependencies: None beyond C preprocessor usage by PCI code.
- Integration role: Keeps IDs centralized so device models avoid magic numbers and stay consistent with guest driver expectations.
- Risks: Duplicates/out-of-date values can cause incorrect guest driver binding.
- Study notes: QEMU-specific IDs are intentionally elsewhere (`pci.h`), so treat this file as mostly standardized ID space.

## `sources/virtualization-containers/qemu/include/hw/pci/pci_regs.h`
- Purpose: Thin wrapper over Linux PCI register definitions with small QEMU-local PM version additions.
- Important symbols/config: Includes `standard-headers/linux/pci_regs.h`; adds `PCI_PM_CAP_VER_1_1/1_2`.
- Dependencies: QEMU vendored Linux header sync.
- Integration role: Shared register/bit definitions for all PCI/PCIe config handling code.
- Risks: Drift vs upstream Linux header can produce mismatched bit definitions.
- Study notes: Most constants are inherited, so real semantics often live in the included Linux header.

## `sources/virtualization-containers/qemu/include/hw/pci/pcie.h`
- Purpose: PCIe capability/extended capability management APIs, slot/hotplug control, ATS/PASID/PRI helpers, ARI/ACS integration.
- Important symbols/config: `PCIExpressDevice` state block, `PCIExpressHotPlugEvent`, `pcie_cap_*` lifecycle, extended cap APIs (`pcie_add/insert/find_capability`), PASID/PRI/ATS helpers.
- Dependencies: `pci_regs.h`, `pcie_regs.h`, `pcie_aer.h`, `pcie_sriov.h`, hotplug core.
- Integration role: Main control plane for PCIe-specific behavior layered atop `PCIDevice`.
- Risks: Capability offset ordering/collision mistakes, hotplug event signaling edge cases, and mis-synced link/slot state.
- Study notes: Follow init order in a real PCIe port/endpoint implementation to understand required capability sequencing.

## `sources/virtualization-containers/qemu/include/hw/pci/pcie_aer.h`
- Purpose: PCIe AER data structures and APIs for error logging, root-port signaling, config emulation, and injection.
- Important symbols/config: `PCIEAERErr`, `PCIEAERLog` (`log_max` bounded by `PCIE_AER_LOG_MAX_LIMIT`), `PCIEAERMsg`, `pcie_aer_*` APIs, `vmstate_pcie_aer_log`.
- Dependencies: `pci_regs.h` AER bitfields.
- Integration role: Supports guest-visible PCIe error reporting path and test/error-injection workflows.
- Risks: Unbounded/incorrect log handling can impact memory or migration; severity/source encoding mistakes alter guest recovery behavior.
- Study notes: Check how root command bits and MSI vector assignment (`pcie_aer_root_set_vector`) tie into interrupt delivery.

## `sources/virtualization-containers/qemu/include/hw/pci/pcie_doe.h`
- Purpose: PCIe DOE capability definitions and runtime mailbox/protocol handling interface.
- Important symbols/config: DOE register offsets/bitfields (`REG32/FIELD`), protocol constants (`PCI_SIG_DOE_*`), `DOEHeader`, `DOEProtocol`, `DOECap`, request/response mailbox helpers.
- Dependencies: `qemu/range.h`, register framework, `PCIDevice`.
- Integration role: Enables structured in-band capability exchanges (including SPDM-related flows) over DOE extended capability.
- Risks: Mailbox length/index errors, unsupported protocol handling, and interrupt/status flag races.
- Study notes: Understand object length/header helpers and protocol dispatch contract (`handle_request(DOECap *)`).

## `sources/virtualization-containers/qemu/include/hw/pci/pcie_host.h`
- Purpose: PCIe host bridge extension over generic PCI host state, primarily MMCONFIG/ECAM mapping management.
- Important symbols/config: `PCIExpressHost` (`base_addr`, `size`, `mmio`), MCFG property names, `pcie_host_mmcfg_*`, ECAM address decode macros (`PCIE_MMCFG_BUS/DEVFN/CONFOFFSET`).
- Dependencies: `pci_host.h`, memory/QOM.
- Integration role: Platform host bridge code uses this to expose PCIe extended config space to guests.
- Risks: Wrong ECAM range mapping can break config access for entire bus ranges.
- Study notes: Validate min/max MMCONFIG size constraints and how enable/update toggles map/unmap behavior.

## `sources/virtualization-containers/qemu/include/hw/pci/pcie_port.h`
- Purpose: Object model for PCIe ports/slots/root-port class hooks, with chassis/slot bookkeeping for hotplug topologies.
- Important symbols/config: `PCIEPort`, `PCIESlot`, chassis helpers, port discovery (`pcie_find_port_*`), `PCIERootPortClass` callbacks/offset fields.
- Dependencies: Bridge/bus/device headers, QOM.
- Integration role: Base abstractions reused by root ports and switch ports to implement PCIe topology and hotplug semantics.
- Risks: Incorrect class offsets or interrupt init/uninit hooks can produce malformed capabilities or broken hotplug interrupts.
- Study notes: Track which concrete device types fill `PCIERootPortClass` function pointers.

## `sources/virtualization-containers/qemu/include/hw/pci/pcie_regs.h`
- Purpose: QEMU-local PCIe register/bit macros not yet (or not fully) in Linux headers, including AER/ACS/DOE constants and link enums.
- Important symbols/config: `PCI_EXT_CAP(...)` builder, alignment macros, `PCIExpLinkSpeed/Width`, AER supported/default masks, capability sizes/versions (`PCI_ERR_VER`, `PCI_ACS_VER`, `PCI_DOE_VER`).
- Dependencies: Relies on `pci_regs.h` base constants and `ctz32`.
- Integration role: Shared low-level constants for PCIe capability emulation code across multiple modules.
- Risks: Bit-mask misuse easily causes guest-visible register corruption.
- Study notes: Useful as quick map from spec terms to code-level constants.

## `sources/virtualization-containers/qemu/include/hw/pci/pcie_sriov.h`
- Purpose: SR-IOV emulation API/state for PF/VF creation, registration, BAR setup, config writes, and runtime querying.
- Important symbols/config: `PCIESriovPF`, `PCIESriovVF`, PF init APIs, user-created VF path, page-size support (`SRIOV_SUP_PGSIZE_MINREQ`), VF lookup/query helpers.
- Dependencies: `pci.h`, PCIe capability framework.
- Integration role: Lets PCIe PF device models expose virtual functions and wire them into QEMU device model/migration flows.
- Risks: PF/VF ownership consistency, VF index bounds, and incorrect SR-IOV capability programming can break VF enumeration.
- Study notes: Compare `pcie_sriov_pf_init` vs `..._from_user_created_vfs` to understand management model differences.

## `sources/virtualization-containers/qemu/include/hw/pci/shpc.h`
- Purpose: SHPC (Standard Hot-Plug Controller) capability/MMIO interface and hotplug callbacks for bridge-managed slots.
- Important symbols/config: `SHPCDevice` state (`config/cmask/wmask/w1cmask`, `mmio`, `sec_bus`, `msi_requested`), lifecycle APIs (`shpc_init/cleanup/free/reset`), VMState helper macros.
- Dependencies: Memory/hotplug core, `pci_device.h`, migration vmstate.
- Integration role: Conventional PCI hotplug path for bridges that expose SHPC instead of (or alongside) PCIe native hotplug.
- Risks: State-mask inconsistencies during migration/load, MSI event tracking bugs, and slot count/config mismatches.
- Study notes: Check how SHPC config writes interact with bridge hotplug callbacks.

## `sources/virtualization-containers/qemu/include/hw/pci/slotid_cap.h`
- Purpose: Minimal API for PCI Slot Identification capability init/cleanup.
- Important symbols/config: `slotid_cap_init(dev, nslots, chassis, offset, errp)`, `slotid_cap_cleanup`.
- Dependencies: `PCIDevice`/Error types (indirect via includes where used).
- Integration role: Adds slot/chassis identity info in config space for bridges/slots where firmware/OS expects it.
- Risks: Wrong `offset` or chassis numbering can confuse guest slot association.
- Study notes: Tiny surface; actual behavior depends on implementation file and bridge integration points.

