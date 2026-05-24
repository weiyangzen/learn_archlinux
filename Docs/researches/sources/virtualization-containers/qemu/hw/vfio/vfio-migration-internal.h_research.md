# Research: sources/virtualization-containers/qemu/hw/vfio/vfio-migration-internal.h

Source group: `group-036345-7e0cedeaa6b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/vfio/pci.c`

- **Purpose:** Core VFIO PCI passthrough implementation for QEMU device lifecycle: realize/init, BAR/ROM/config exposure, INTx/MSI/MSI-X wiring, reset paths, migration save/load hooks, and teardown.
- **Important symbols/configuration:**  
  `vfio_intx_*`, `vfio_msi_*`, `vfio_msix_*` handle interrupt modes and KVM irqfd acceleration; `vfio_pci_read_config`/`vfio_pci_write_config` merge emulated vs physical config bits; `vfio_msix_early_setup` + `vfio_msix_setup` split MSI-X discovery and capability install; `vfio_pci_config_setup`, `vfio_pci_interrupt_setup`, `vfio_pci_realize`, `vfio_exitfn`, `vfio_pci_reset` are main lifecycle pivots.  
  Property table exposes many runtime knobs (`x-no-kvm-*`, `x-no-mmap`, `display`, `enable-migration`, `x-msix-relocation`, `skip-vsc-check`, `x-vpasid-cap-offset`, etc.).
- **Dependencies:** Heavy coupling to QEMU PCI core, KVM irqchip/irqfd APIs, Linux VFIO ioctls, migration/vmstate framework, iommufd/vIOMMU, display/ramfb path, and quirk modules.
- **Integration role:** Acts as the VFIO PCI “orchestrator” binding kernel VFIO device semantics into QEMU PCI device model and machine/migration framework.
- **Risks:**  
  Interrupt mode transitions are stateful and error-prone (INTx pending/EOI, KVM accel fallback).  
  BAR mmap enable/disable heuristics can trade latency vs throughput unpredictably.  
  Capability emulation/relocation (MSI-X, REBAR, PASID) can create guest compatibility issues if offsets/sizes are wrong.  
  Reset fallback ladder (quirk, FLR, hot reset, PM) may leave devices in partial states on edge hardware.
- **Study notes:** Read in this order for comprehension: `vfio_pci_realize` -> config setup -> capability injection -> interrupt setup -> reset (`vfio_pci_reset`) -> exit (`vfio_exitfn`). Then deep-dive INTx and MSI-X state machines separately.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/pci.h`

- **Purpose:** Primary data model and API surface for VFIO PCI devices.
- **Important symbols/configuration:**  
  `VFIOPCIDevice` aggregates VFIO base device, interrupt state (`VFIOINTx`, `VFIOMSIVector`, `VFIOMSIXInfo`), BAR/VGA/ROM state, quirk flags, migration/display controls, and notifier hooks.  
  Feature bits (`VFIO_FEATURE_ENABLE_*`) and helper predicates (`vfio_pci_is`, `vfio_is_vga`, `vfio_is_base_display`) are key control helpers.
- **Dependencies:** QEMU memory/PCI/object model, VFIO device and region abstractions, KVM, display header.
- **Integration role:** Contract between `pci.c`, quirk code, display, migration, and external VFIO helpers.
- **Risks:** Struct is broad and state-dense; misuse of fields across lifecycle phases can cause leaks or invalid notifier/irq state.
- **Study notes:** Keep a field map by subsystem (interrupts, config emulation, migration, display, reset) when tracing behavior in `pci.c`.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/region.c`

- **Purpose:** Generic VFIO region access/mapping layer for MMIO/PIO regions.
- **Important symbols/configuration:**  
  `vfio_region_read/write` perform endian-correct accesses and trigger `vfio_eoi` callback.  
  `vfio_region_setup` discovers flags/size and sparse mmap caps.  
  `vfio_region_mmap` maps sparse/full ranges with alignment strategy (up to 1GiB), creates RAM-backed subregions, and optionally attaches dma-buf metadata.  
  `vfio_region_*_set_enabled/unmap/exit/finalize` manage runtime visibility and cleanup.
- **Dependencies:** VFIO region info/caps, QEMU MemoryRegion/RAMBlock, monitor/error/trace infra.
- **Integration role:** Shared backend for PCI BARs and display regions; provides fast mmap path plus fallback emulated I/O path.
- **Risks:** Sparse mmap overlap validation is critical; partial mmap failures require careful unwind. dma-buf creation failures can silently reduce advanced DMA interop.
- **Study notes:** Verify call sites that toggle mmaps (`vfio_mmap_set_enabled`) because region-level behavior directly impacts passthrough performance and INTx handling.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/spapr.c`

- **Purpose:** sPAPR-specific VFIO container logic for DMA window management and RAM preregistration.
- **Important symbols/configuration:**  
  `VFIOSpaprContainer` extends legacy container with prereg listener and host DMA window list.  
  `vfio_prereg_listener_region_add/del` issue `VFIO_IOMMU_SPAPR_{REGISTER,UNREGISTER}_MEMORY`.  
  `vfio_spapr_create_window` computes page size and multilevel TCE layout, creates DMA window via ioctl.  
  `vfio_spapr_container_setup/release` initialize/remove windows and memory listener.
- **Dependencies:** VFIO legacy container, KVM sPAPR hooks, MemoryListener and IOMMU memory regions.
- **Integration role:** Bridges guest RAM/IOMMU layout to host sPAPR TCE programming semantics.
- **Risks:** Alignment assumptions are strict; window overlap and unsupported multilevel tables are hard failure paths. Runtime preregistration failure can raise `hw_error`.
- **Study notes:** Distinguish behavior for `VFIO_SPAPR_TCE_IOMMU` vs `VFIO_SPAPR_TCE_v2_IOMMU`; window lifecycle differs significantly.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/trace-events`

- **Purpose:** Central tracepoint catalog for VFIO subsystems (PCI, region, listener, migration, iommufd, quirks, display).
- **Important symbols/configuration:** Trace names mirror function-level state transitions (`vfio_intx_*`, `vfio_msix_*`, `vfio_region_*`, `vfio_spapr_*`, `vfio_migration_*`, etc.).
- **Dependencies:** QEMU trace backend generation pipeline.
- **Integration role:** Operational observability layer for debugging timing-sensitive passthrough behavior.
- **Risks:** Missing/disabled traces reduce diagnosability of race/perf issues; format drift can break tooling assumptions.
- **Study notes:** Build a minimal trace profile per problem domain (interrupts vs migration vs mapping) instead of enabling everything.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/trace.h`

- **Purpose:** Thin include wrapper to generated VFIO trace header.
- **Important symbols/configuration:** Includes `trace/trace-hw_vfio.h`.
- **Dependencies:** QEMU trace codegen.
- **Integration role:** Ensures VFIO C files can call tracepoints with one local include.
- **Risks:** Low; mainly build-system coupling.
- **Study notes:** If trace symbol errors occur, inspect trace generation step and this include path.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/types.h`

- **Purpose:** Canonical QOM type-name constants for VFIO PCI classes.
- **Important symbols/configuration:** `TYPE_VFIO_PCI_DEVICE`, `TYPE_VFIO_PCI`, `TYPE_VFIO_PCI_NOHOTPLUG`.
- **Dependencies:** QOM type registration in implementation files.
- **Integration role:** Shared naming contract across object registration and lookup.
- **Risks:** Renaming breaks migration/QOM compatibility paths if not coordinated.
- **Study notes:** Track where each type is registered (`pci.c`) and where each variant is expected by machine code.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/vfio-display.h`

- **Purpose:** Internal structures for VFIO display/ramfb/dmabuf integration.
- **Important symbols/configuration:**  
  `VFIODMABuf` tracks dmabuf objects plus cursor/position update counters.  
  `VFIODisplay` holds console, RAMFB state, EDID region/registers/blob/timer, display buffer region/surface, and dmabuf queues.
- **Dependencies:** UI console, ramfb, VFIO region layer.
- **Integration role:** Shared state between VFIO display probe/reset/finalize and migration subsection logic.
- **Risks:** Lifetime ordering (EDID regs/timers/dmabufs/surface) can leak or use-after-free if cleanup sequencing is wrong.
- **Study notes:** Pair this header with `vfio_display_*` call flow in `pci.c` and display source file.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/vfio-helpers.h`

- **Purpose:** Helper API declarations for VFIO capability parsing, bitmap/device info, and KVM VFIO-fd linkage.
- **Important symbols/configuration:** `vfio_get_*_cap` walkers, `vfio_get_device_info`, `vfio_bitmap_alloc`, `vfio_kvm_device_add_fd/del_fd`, global `vfio_kvm_device_fd`.
- **Dependencies:** Linux VFIO uapi (guarded by `CONFIG_LINUX`), common error paths.
- **Integration role:** Utility layer consumed by multiple VFIO modules (`pci.c`, region/container paths).
- **Risks:** Capability parsing mistakes propagate as subtle feature misdetection.
- **Study notes:** Verify cap-chain traversal logic against kernel struct layout when debugging missing feature exposure.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/vfio-iommufd.h`

- **Purpose:** Data structures for iommufd-backed VFIO container model.
- **Important symbols/configuration:**  
  `VFIOIOASHwpt` represents HW page-table bindings and attached device list.  
  `VFIOIOMMUFDContainer` extends `VFIOContainer` with backend pointer, IOAS id, and HWPT list.
- **Dependencies:** VFIO container core, iommufd backend.
- **Integration role:** Type/structure contract for iommufd container implementation and device attach paths.
- **Risks:** Incorrect HWPT/device list management can break attach/detach and hot-reset dependency handling.
- **Study notes:** Correlate with iommufd trace-events to follow lifecycle.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/vfio-listener.h`

- **Purpose:** Public API for VFIO memory listener registration lifecycle.
- **Important symbols/configuration:** `vfio_listener_register`, `vfio_listener_unregister`.
- **Dependencies:** VFIOContainer and memory listener implementation units.
- **Integration role:** Entry points used during container setup/teardown to track guest memory map changes.
- **Risks:** If listener registration fails or is skipped, DMA map/unmap sync breaks.
- **Study notes:** Pair with `listener.c` traces (`vfio_listener_region_*`, `vfio_iommu_map_notify`) when debugging mapping issues.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/vfio-migration-internal.h`

- **Purpose:** Internal VFIO migration state definitions, delimiter flags, and helper APIs.
- **Important symbols/configuration:**  
  `VFIO_MIG_FLAG_*` stream delimiters; `VFIOMigration` holds device migration fd/buffers/size estimates/state notifiers/multifd flags; APIs for realize/exit/state transitions/save/load accounting.
- **Dependencies:** VFIO uapi migration states, QEMU migration framework, notifier infra.
- **Integration role:** Contract between VFIO device code and migration engine, including multifd transfer path.
- **Risks:** Stream flag/state mismatch can corrupt migration protocol; size fields are explicitly estimates and must not be trusted as exact.
- **Study notes:** Audit transitions around precopy/stopcopy and recover-state handling first; that is where correctness pressure is highest.

---

## FILE: `sources/virtualization-containers/qemu/hw/vfio/vfio-region.h`

- **Purpose:** Shared abstraction for a VFIO mappable/accessed region.
- **Important symbols/configuration:**  
  `VFIOMmap` (subrange mapping metadata + MemoryRegion), `VFIORegion` (device binding, fd offset, flags, mmap list, posting behavior), and region API prototypes.
- **Dependencies:** QEMU memory subsystem and VFIO device abstraction.
- **Integration role:** Header contract consumed by PCI/display and generic region implementation.
- **Risks:** `post_wr` and `nr_mmaps/mmaps` semantics must stay consistent with `region.c`; mismatch affects ordering/perf/correctness.
- **Study notes:** Treat this as the structural map before reading `vfio_region_mmap()` logic.

