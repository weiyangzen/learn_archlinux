# Research: sources/virtualization-containers/qemu/hw/pci/pci-internal.h

Source group: `group-036298-5ef32feb9bea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/pci/Kconfig`
- **Purpose:** Defines build-time feature flags for PCI/PCIe subsystems.
- **Important config:** `PCI`, `PCI_EXPRESS` (`select PCI`), `PCI_DEVICES`, `PCIE_DEVICES`, `MSI_NONBROKEN`.
- **Integration role:** `MSI_NONBROKEN` gates whether MSI/MSI-X capabilities are exposed globally.
- **Dependencies:** Consumed by Meson/compilation paths and runtime globals (`msi_nonbroken`).
- **Risks:** Wrong board/controller selection of `MSI_NONBROKEN` changes guest-visible device capabilities across machines.
- **Study notes:** Track which machine/interrupt-controller code sets these symbols.

## `sources/virtualization-containers/qemu/hw/pci/meson.build`
- **Purpose:** Declares PCI subsystem sources and conditional build wiring.
- **Important config:** `system_ss.add_all(when: 'CONFIG_PCI', if_true: pci_ss)`; PCIe port/host files only with `CONFIG_PCI_EXPRESS`.
- **Integration role:** Always includes `pcie.c`/`pcie_aer.c` in `pci_ss` to support PCIe devices even on non-PCIe buses.
- **Dependencies:** Core PCI files (`pci.c`, `msi.c`, `msix.c`, bridge/host/cmd files); stub path (`pci-stub.c`) for no-PCI targets.
- **Risks:** Misconfigured build options can silently swap full PCI logic for stubs.
- **Study notes:** Keep build graph in mind when tracing symbol availability.

## `sources/virtualization-containers/qemu/hw/pci/msi.c`
- **Purpose:** Implements MSI capability lifecycle, masking, pending handling, and delivery.
- **Important symbols/config:** Global `bool msi_nonbroken`; `msi_init/uninit/reset`; `msi_write_config`; `msi_notify`; `msi_set_mask`; `msi_prepare_message`.
- **Dependencies:** `pci_add_capability/pci_del_capability`, PCI config masks (`wmask/cmask`), Xen hooks (`xen_evtchn_*`, `xen_is_pirq_msi`), `msi_trigger` callback set by PCI core.
- **Integration role:** Called from `pci_default_write_config`; enforces INTx/MSI exclusivity and message generation semantics.
- **Risks:** Vector count clamping, mask/pending edge cases, and global `msi_nonbroken` policy can alter guest behavior; many `assert()` paths.
- **Study notes:** Follow `msi_init -> msi_write_config -> msi_notify -> msi_send_message` path first.

## `sources/virtualization-containers/qemu/hw/pci/msix.c`
- **Purpose:** Implements MSI-X table/PBA emulation, masking, pending bits, vector notifiers, migration save/load.
- **Important symbols/config:** `msix_init`, `msix_init_exclusive_bar`, `msix_write_config`, `msix_notify`, `msix_set_vector_notifiers`, `vmstate_msix`.
- **Dependencies:** MSI common send path (`msi_send_message`), MemoryRegion MMIO ops for table/PBA, Xen snooping/remap logic, migration VMState/QEMUFile.
- **Integration role:** Device-facing MSI-X API and host-facing notifiers for irqfd-like users.
- **Risks:** Table/PBA BAR overlap validation is strict; notifier setup rollback paths must stay correct; masked/pending delivery races are subtle.
- **Study notes:** Distinguish function mask vs per-vector mask; both affect delivery and notifier transitions.

## `sources/virtualization-containers/qemu/hw/pci/pci-hmp-cmds.c`
- **Purpose:** Human monitor commands for PCI introspection and PCIe AER error injection.
- **Important symbols/config:** `hmp_info_pci`, `hmp_info_pci_device`, `pcibus_dev_print`, `hmp_pcie_aer_inject_error`.
- **Dependencies:** QMP backend (`qmp_query_pci`), class descriptors (`get_class_desc`), AER helpers (`pcie_aer_parse_error_string`, `pcie_aer_inject_error`), monitor/qdict APIs.
- **Integration role:** CLI diagnostics layer over PCI/QMP model.
- **Risks:** Error injection accepts numeric/raw status paths; incorrect flags/header usage can produce unrealistic tests.
- **Study notes:** Useful map of what PCI state is surfaced to operators.

## `sources/virtualization-containers/qemu/hw/pci/pci-internal.h`
- **Purpose:** Internal PCI declarations shared across PCI implementation units.
- **Important symbols/config:** `pci_class_desc`, global `pci_host_bridges`, `get_class_desc`, `pci_find_bus_nr`, `pcibus_dev_print`, `pcie_aer_parse_error_string`.
- **Dependencies:** Ties monitor/QMP code with core PCI bus traversal.
- **Integration role:** Small but central contract boundary for internal helpers.
- **Risks:** Changes here ripple across many C units.
- **Study notes:** Read alongside `pci.c` and command files to follow call graph.

## `sources/virtualization-containers/qemu/hw/pci/pci-qmp-cmds.c`
- **Purpose:** QMP implementation of `query-pci`.
- **Important symbols/config:** `qmp_query_pci`, recursive builders `qmp_query_pci_bus/devices/device/bridge/regions`.
- **Dependencies:** `pci_host_bridges`, `pci_find_bus_nr`, bridge range helpers (`pci_bridge_get_base/limit`), QAPI list/object allocators.
- **Integration role:** Machine-readable PCI topology snapshot consumed by HMP and external tooling.
- **Risks:** Traversal depends on bus numbering/config bytes; stale/misconfigured bridge registers can produce misleading topology.
- **Study notes:** Good reference for which PCI fields QEMU treats as public telemetry.

## `sources/virtualization-containers/qemu/hw/pci/pci-stub.c`
- **Purpose:** Stub implementations when PCI is not compiled/supported.
- **Important symbols/config:** Defines `msi_nonbroken`, `pci_available`; returns null/false or `g_assert_not_reached()` for unsupported APIs.
- **Dependencies:** Linked when real PCI subsystem is absent (`stub_ss` in Meson).
- **Integration role:** Satisfies link-time symbols for generic code paths.
- **Risks:** Accidental runtime entry into `g_assert_not_reached()` indicates feature/build mismatch.
- **Study notes:** Check this first when behavior looks like “PCI silently unavailable.”

## `sources/virtualization-containers/qemu/hw/pci/pci.c`
- **Purpose:** Core PCI bus/device manager: realization, config-space semantics, BAR mapping, IRQ routing, capabilities, migration, IOMMU interactions.
- **Important symbols/config:** `pci_default_{read,write}_config`, `pci_register_bar`, `pci_update_mappings`, `pci_add_capability`, `pci_qdev_realize/unrealize`, `pci_requester_id`, `pci_device_get_iommu_bus_devfn`, `vmstate_pci_device`.
- **Dependencies:** MSI/MSI-X modules, bridge/sriov/pcie helpers, QOM/qdev lifecycle, migration VMState, memory regions, Xen event channel hooks.
- **Integration role:** Central coordination point for almost all PCI behavior in QEMU.
- **Risks:** High-complexity cross-cutting logic (hotplug, multifunction rules, BAR validity checks, IOMMU aliasing, migration compatibility); many behavior gates in masks and capability bits.
- **Study notes:** Build mental model in layers: realize path, config write path, interrupt path, mapping path, migration path.

## `sources/virtualization-containers/qemu/hw/pci/pci_bridge.c`
- **Purpose:** PCI-to-PCI bridge support: bus creation, forwarding windows, bridge-specific config/reset behavior, vendor caps.
- **Important symbols/config:** `pci_bridge_initfn/exitfn`, `pci_bridge_write_config`, `pci_bridge_update_mappings`, `pci_bridge_get_base/limit`, `pci_bridge_qemu_reserve_cap_init`.
- **Dependencies:** Parent/secondary `PCIBus`, memory alias regions, ACPI AML bridge interface, PCI core write path.
- **Integration role:** Implements bridge filtering and secondary bus topology mechanics.
- **Risks:** Window/base-limit programming errors can hide or overexpose address ranges; reset/hot-reset sequencing affects downstream devices.
- **Study notes:** Focus on alias region lifecycle (`init/del/cleanup/update`) to understand forwarding behavior.

## `sources/virtualization-containers/qemu/hw/pci/pci_host.c`
- **Purpose:** Host bridge config mechanism and generic config space read/write dispatch.
- **Important symbols/config:** `pci_host_config_{read,write}_common`, `pci_data_{read,write}`, `pci_host_conf_*_ops`, `vmstate_pcihost`, property `x-config-reg-migration-enabled`.
- **Dependencies:** PCI bus/device lookup (`pci_find_device`), legacy CF8/CFC-style access model, migration framework.
- **Integration role:** Bridges guest config transactions into per-device config handlers with hotplug/eject visibility rules.
- **Risks:** Access gating around partially hotplugged/ejected devices is subtle; extended-config limit handling depends on bus capabilities.
- **Study notes:** This is the entry path from host bridge MMIO/PIO into PCI config emulation.

## `sources/virtualization-containers/qemu/hw/pci/pcie.c`
- **Purpose:** PCIe capability and extended capability helpers, link/slot state management, hotplug event flow, FLR, ARI/ATS/ACS/PASID/PRI support bits.
- **Important symbols/config:** `pcie_cap_init`, `pcie_cap_slot_*`, `pcie_sync_bridge_lnk`, `pcie_add_capability/pcie_insert_capability`, `pcie_cap_flr_write_config`, `pcie_pasid_*`, `pcie_ats_enabled`, `pcie_pri_enabled`.
- **Dependencies:** PCI core config/mask machinery, MSI/MSI-X/INTx notification paths, bridge secondary bus traversal, trace hooks.
- **Integration role:** Encodes PCIe-specific behavior layered on generic PCI devices/bridges.
- **Risks:** Hotplug state machine and slot control/status interactions are easy to regress; capability insertion APIs rely on caller correctness for overlap safety.
- **Study notes:** Trace slot event path (`write_config -> event status -> notify`) and link sync path for realistic guest interactions.

