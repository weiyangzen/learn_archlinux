# Research: sources/virtualization-containers/qemu/hw/pci-bridge/pci_expander_bridge_stubs.c

Source group: `group-036300-94608d2f8a09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/pci-bridge/Kconfig`
- **Purpose:** Build-time feature gates for PCI/PCIe/CXL bridge device families in `hw/pci-bridge`.
- **Important config symbols:** `PCI_BRIDGE`, `PCIE_PORT`, `PCIE_PCI_BRIDGE`, `PXB`, `XIO3130`, `IOH3420`, `I82801B11`, `SIMBA`, `CXL`.
- **Dependency model:** Most symbols default to `y` when generic PCI device support is enabled; PCIe/CXL entries additionally require `PCI_EXPRESS`, `MSI_NONBROKEN`, and for CXL also `PXB`.
- **Integration role:** Drives Meson source selection via `CONFIG_*` defines, controlling which emulation objects are compiled.
- **Risks:** Misaligned `depends on` and `default` rules can silently drop devices from builds, especially CXL (`PXB` coupling).
- **Study notes:** Cross-check with `meson.build` to verify every `CONFIG_*` branch has matching source inclusion and stub coverage.

## `sources/virtualization-containers/qemu/hw/pci-bridge/cxl_downstream.c`
- **Purpose:** Emulates a CXL switch downstream port device (`TYPE_CXL_DSP`) on top of `PCIESlot`.
- **Important symbols/config:** `CXLDownstreamPort`, DVSEC/AER/MSI offsets (`0x70/0x90/0x100/...`), `cxl_dsp_realize`, `cxl_dsp_config_write`, `build_dvsecs`, `cxl_dsp_reset`.
- **Dependencies:** PCIe bridge/capability stack (`pci_bridge_*`, `pcie_cap_*`, `pcie_aer_*`, chassis slot APIs), CXL component register/DVSEC helpers, MSI.
- **Integration role:** Provides switch downstream endpoint behavior plus CXL component register BAR and CXL DVSECs; exposes `INTERFACE_CXL_DEVICE`.
- **Risks:** DVSEC write path logs unimplemented features (`UNMASK_SBR`, `ALT_MEMID_EN`) without functional support; hardcoded DVSEC field values/comments indicate spec-behavior gaps.
- **Study notes:** Compare realization/reset/error-unwind flow with `xio3130_downstream.c` and CXL root/upstream ports for shared patterns and potential refactor targets.

## `sources/virtualization-containers/qemu/hw/pci-bridge/cxl_root_port.c`
- **Purpose:** Implements CXL 2.0 root port (`TYPE_CXL_ROOT_PORT`) by extending generic PCIe root-port behavior.
- **Important symbols/config:** `CXLRootPort`, `CXL_ROOT_PORT_DID`, MSI vector logic (`cxl_rp_aer_vector`), `cxl_rp_realize`, `cxl_rp_write_config`, DVSEC offsets after AER/ACS.
- **Dependencies:** `PCIERootPortClass` parent hooks (`parent_realize`, reset phases), MSI, AER root functions, bridge reserve capability, CXL DVSEC/component register APIs.
- **Integration role:** CXL-aware root port with reserve properties (`bus/io/mem/pref*`), CXL component BAR, and CXL DVSEC chain.
- **Risks:** Similar DVSEC write limitations as downstream; AER vector logic aborts on unsupported allocation counts; resource reserve settings can disable IO decode masks.
- **Study notes:** Read alongside `pcie_root_port.c` and `gen_pcie_root_port.c` to understand overridden vs inherited root-port behavior.

## `sources/virtualization-containers/qemu/hw/pci-bridge/cxl_upstream.c`
- **Purpose:** Emulates CXL switch upstream port (`TYPE_CXL_USP`) with DOE/CDAT support.
- **Important symbols/config:** `CXL_UPSTREAM_PORT_*` offsets, `cxl_usp_realize/reset/read_config/write_config`, `build_cdat_table`, DOE protocol table `doe_cdat_prot`.
- **Dependencies:** PCIe bridge/caps/AER/MSI, CXL component/DVSEC helpers, DOE mailbox APIs, CDAT table construction/free callbacks.
- **Integration role:** Upstream CXL switch device exposing CXL component BAR plus CDAT retrieval through DOE for topology/performance metadata.
- **Risks:** CDAT path assumes valid `entry_handle` indexing; hardcoded synthetic latency/bandwidth values; several spec fields marked uncertain (`WTF?` comments), indicating model fidelity debt.
- **Study notes:** Track lifecycle of `cxl_doe_cdat_init/update` and how child downstream ports populate IDs used in generated CDAT entries.

## `sources/virtualization-containers/qemu/hw/pci-bridge/gen_pcie_root_port.c`
- **Purpose:** Generic concrete PCIe root port device (`pcie-root-port`) layered on abstract root-port base.
- **Important symbols/config:** `GenPCIERootPort`, VMState `vmstate_rp_dev`, MSIX init (`msix_init_exclusive_bar`), reserve properties, compatibility IO-range logic.
- **Dependencies:** `TYPE_PCIE_ROOT_PORT` parent class hooks, MSIX subsystem, migration framework, bridge reserve capability API.
- **Integration role:** Default root-port implementation used by machine models that need a generic rather than vendor-specific RP.
- **Risks:** ABI-compatibility workaround intentionally preserves historically broken IO reserve behavior under specific machine/hotplug conditions.
- **Study notes:** Inspect comment around commit `211afe5c69b59` for migration/compat constraints before changing reserve defaults.

## `sources/virtualization-containers/qemu/hw/pci-bridge/i82801b11.c`
- **Purpose:** Emulates Intel ICH9 DMI-to-PCI bridge (`i82801b11-bridge`).
- **Important symbols/config:** `I82801b11Bridge`, SSVID capability setup at offset `0x50`, class/revision IDs from Intel/ICH9 constants.
- **Dependencies:** Conventional PCI bridge helpers (`pci_bridge_initfn`, `pci_bridge_ssvid_init`, reset/config write), VMState migration.
- **Integration role:** Legacy chipset-specific bridge model used by ICH9-based machine compositions.
- **Risks:** Minimal feature surface; fidelity depends on static IDs/interface code only, with limited runtime behavior beyond generic bridge.
- **Study notes:** Use as a reference for lightweight vendor bridge modeling and migration registration pattern.

## `sources/virtualization-containers/qemu/hw/pci-bridge/ioh3420.c`
- **Purpose:** Emulates Intel X58 IOH 3420 PCIe root port (`ioh3420`).
- **Important symbols/config:** Device/revision IDs (`0x3420`, `0x2`), MSI/AER/EXP offsets, `ioh3420_aer_vector`, class wiring into `PCIERootPortClass`.
- **Dependencies:** `TYPE_PCIE_ROOT_PORT` inheritance, MSI, AER log migration fields, PCIe root-port hooks (`interrupts_init`, offsets).
- **Integration role:** Vendor-modeled root port alternative to generic RP for chipset-accurate machine setups.
- **Risks:** AER vector helper aborts for unexpected vector counts; behavior tied to MSI allocation outcomes.
- **Study notes:** Compare against CXL RP and generic RP: this file mainly specializes identity, offsets, and interrupt policy.

## `sources/virtualization-containers/qemu/hw/pci-bridge/meson.build`
- **Purpose:** Build graph for `hw/pci-bridge` source set.
- **Important symbols/config:** `pci_ss.add(when: 'CONFIG_*', if_true: files(...))`, fallback to `pci_expander_bridge_stubs.c` when `CONFIG_PXB` is off.
- **Dependencies:** Meson `source_set` plus Kconfig-generated `CONFIG_*` values.
- **Integration role:** Binds feature toggles to concrete compilation units and injects resulting `pci_ss` into `system_ss` when `CONFIG_PCI`.
- **Risks:** Missing source in a branch or missing stub can cause link failures in partial configs.
- **Study notes:** Keep this synchronized with Kconfig additions/removals; CXL support currently bundles root/upstream/downstream together.

## `sources/virtualization-containers/qemu/hw/pci-bridge/pci_bridge_dev.c`
- **Purpose:** Implements standard PCI bridge devices (`pci-bridge`, `pci-bridge-seat`) with SHPC hotplug and optional MSI.
- **Important symbols/config:** `PCIBridgeDev`, properties (`chassis_nr`, `msi`, `shpc`, reserve sizes), hotplug callbacks, VMState with conditional SHPC state.
- **Dependencies:** Generic PCI bridge core, SHPC, SlotID cap, MSI, QEMU reserve capability, hotplug handler interface.
- **Integration role:** Main conventional PCI bridge used by machine configs; also reused for multiseat variant by device ID override.
- **Risks:** Complex init/unwind path across SHPC/slotid/MSI/capability; user-forced `msi=on` can fail on unsupported machine MSI semantics.
- **Study notes:** Follow realize error labels and `exitfn` symmetry carefully before touching capability order or hotplug behavior.

## `sources/virtualization-containers/qemu/hw/pci-bridge/pci_expander_bridge.c`
- **Purpose:** Implements PXB family (PCI/PCIe/CXL expander bridges), custom root-bus types, and CXL host bridge handling.
- **Important symbols/config:** `PXBBus`, `PXBDev/PXBPCIEDev/PXBCXLDev` flows, `pxb_dev_realize_common`, `pxb_register_bus`, `pxb_map_irq_fn`, `pxb_cxl_hook_up_registers`, reset logic for CXL host decoder capabilities.
- **Dependencies:** PCI host bridge framework, bus hierarchy APIs, NUMA state, CXL component register APIs, board/machine hooks, QOM type system.
- **Integration role:** Creates additional host bridges/root buses with configurable bus number/NUMA association; CXL path adds host register MMIO plumbing.
- **Risks:** Bus-number uniqueness and root-bus-only constraints are strict; CXL register-space placement can fail on insufficient host window; IRQ swizzle compensation is subtle and easy to regress.
- **Study notes:** This is central topology glue; trace both object graph (device/host/bus) and firmware path functions (`root_bus_path`, OFW unit address).

## `sources/virtualization-containers/qemu/hw/pci-bridge/pci_expander_bridge_stubs.c`
- **Purpose:** No-op fallback when `CONFIG_PXB` is disabled.
- **Important symbols/config:** Stubbed `pxb_cxl_hook_up_registers(...)`.
- **Dependencies:** Same header/API surface as real implementation to satisfy link-time references.
- **Integration role:** Keeps machine code compiling without PXB support.
- **Risks:** Silent no-op can hide missing feature enablement at runtime.
- **Study notes:** Ensure all externally visible PXB functions have stubs if more APIs are added.

## `sources/virtualization-containers/qemu/hw/pci-bridge/pcie_pci_bridge.c`
- **Purpose:** Emulates generic PCIe-to-PCI bridge (`pcie-pci-bridge`) with SHPC hotplug, PCIe caps, AER, optional MSI.
- **Important symbols/config:** `PCIEPCIBridge`, realize/reset/config-write handlers, property `msi`, VMState with SHPC state.
- **Dependencies:** PCI bridge core + SHPC/SlotID-like hotplug callbacks from `pci_bridge_dev_*`, PCIe cap/AER init, MSI.
- **Integration role:** Transition bridge device between PCIe fabric and subordinate conventional PCI bus.
- **Risks:** Realize unwind ordering across cap/SHPC/MSI is delicate; explicit `msi=on` can fail when unsupported.
- **Study notes:** Compare with `pci_bridge_dev.c` for hotplug behavior parity and with root-port files for PCIe cap handling differences.

## `sources/virtualization-containers/qemu/hw/pci-bridge/pcie_root_port.c`
- **Purpose:** Abstract base class for PCIe root ports (`TYPE_PCIE_ROOT_PORT`), shared by vendor/generic/CXL subclasses.
- **Important symbols/config:** Core handlers `rp_realize`, `rp_write_config`, `rp_reset_hold`, `rp_exit`; class hooks in `PCIERootPortClass` (`interrupts_*`, offsets, vectors); default link speed/width post-init.
- **Dependencies:** PCIe caps (slot/root/AER/ACS/ARI/FLR), chassis/slot management, bridge init/reset helpers.
- **Integration role:** Defines canonical root-port lifecycle and config-write sequencing; subclasses mainly set IDs/offsets/policies.
- **Risks:** Capability ordering and reset sequence are foundational; regressions impact all derived root-port devices.
- **Study notes:** Treat as behavioral contract for all root-port subclasses; audit subclass overrides for divergence (`cxl_root_port`, `gen_pcie_root_port`, `ioh3420`).

## `sources/virtualization-containers/qemu/hw/pci-bridge/simba.c`
- **Purpose:** Emulates Sun Simba/APB PCI bridge.
- **Important symbols/config:** `simba_pci_bridge_realize`, vendor/device/revision IDs, explicit reset-time config values (command/status/IO range fields).
- **Dependencies:** Generic PCI bridge helpers and VMState `vmstate_pci_device`.
- **Integration role:** Legacy platform-specific bridge for Sun4u-related configurations.
- **Risks:** Manual config register initialization differs from generic bridge defaults; changes need chipset-doc alignment.
- **Study notes:** Keep comments tied to APB manual assumptions; this file intentionally encodes hardware-specific reset quirks.

## `sources/virtualization-containers/qemu/hw/pci-bridge/xio3130_downstream.c`
- **Purpose:** Emulates TI XIO3130 downstream PCIe switch port.
- **Important symbols/config:** Offsets for MSI/SSVID/EXP/AER, `xio3130_downstream_realize`, slot/chassis integration, VMState with AER log.
- **Dependencies:** PCIe slot/capability APIs, MSI, AER, chassis slot management, generic bridge init.
- **Integration role:** Concrete downstream switch component for PCIe topologies; baseline model reused conceptually by CXL downstream implementation.
- **Risks:** MSI support failures are tolerated only as `-ENOTSUP`; robust cleanup relies on goto path correctness.
- **Study notes:** Useful baseline for understanding incremental CXL additions in `cxl_downstream.c`.

## `sources/virtualization-containers/qemu/hw/pci-bridge/xio3130_upstream.c`
- **Purpose:** Emulates TI XIO3130 upstream PCIe switch port.
- **Important symbols/config:** `xio3130_upstream_realize/write_config/reset`, MSI/SSVID/EXP/AER offsets, VMState for PCIe port + AER log.
- **Dependencies:** Generic PCIe port+bridge helpers, MSI, AER, migration framework.
- **Integration role:** Upstream counterpart to `xio3130_downstream`, anchoring switch-side uplink behavior.
- **Risks:** Narrow feature model (no DOE/CXL-specific logic), so unsuitable for richer CXL semantics; error unwinding still ordering-sensitive.
- **Study notes:** Compare against `cxl_upstream.c` to see added CXL behaviors (DVSEC/component BAR/DOE-CDAT) beyond the XIO3130 baseline.

