# Research: sources/virtualization-containers/qemu/hw/i386/intel_iommu_internal.h

Source group: `group-036249-94732822f0a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/i386/intel_iommu.c`
- **Purpose**: Main VT-d device model for QEMU x86 (`TYPE_INTEL_IOMMU_DEVICE`), covering DMA translation, interrupt remapping, queued invalidation, PASID/scalable mode, PRI/ATS flows, MMIO register emulation, migration, and per-device IOMMU address spaces.
- **Important symbols/configuration**:
  - Core translation/caching paths: `vtd_do_iommu_translate`, `vtd_iova_to_sspte`, `vtd_iova_to_fspte`, `vtd_lookup_iotlb`, `vtd_update_iotlb`.
  - Invalidation machinery: register-based (`vtd_handle_ccmd_write`, `vtd_handle_iotlb_write`) and QI descriptor-based (`vtd_fetch_inv_desc`, `vtd_process_*_desc`).
  - Fault reporting: `vtd_report_*fault`, FRCD/FSTS/FECTL handling, `vtd_qualified_faults`, `vtd_recoverable_faults`.
  - Address-space switching/PT fast path: `vtd_switch_address_space`, `vtd_pt_enable_fast_path`.
  - PASID cache synchronization and host propagation hooks: `vtd_pasid_cache_sync[_locked]`, `vtd_propagate_guest_pasid`.
  - Device properties: `version`, `eim`, `aw-bits`, `caching-mode`, `x-scalable-mode`, `x-flts`, `snoop-control`, `x-pasid-mode`, `svm`, `stale-tm`, `fs1gp`.
- **Dependencies**:
  - Internal VT-d definitions (`intel_iommu_internal.h`) and optional accel integration (`intel_iommu_accel.h`).
  - QEMU memory/IOMMU APIs (`IOMMUMemoryRegion`, notifiers, `memory_region_notify_iommu*`, `dma_memory_read/write`).
  - x86 integration (`x86-iommu`, APIC/MSI paths), KVM helpers, migration VMState.
- **Integration role**:
  - Registered into x86 PCI IOMMU ops (`pci_setup_iommu`), supplies DMA address spaces per device/PASID.
  - Interacts with VFIO/IOMMUFD through host-IOMMU-device map (`vtd_host_iommu_dev`) and PASID propagation.
  - Exposes VT-d MMIO register block at Q35 IOMMU address and handles firmware/guest programming semantics.
- **Risks**:
  - Concurrency complexity: mixed BQL + `iommu_lock` + notifier callbacks; ordering mistakes can cause stale mappings or races.
  - Spec compliance edge cases: many fallback paths for guest misprogramming; subtle behavior differences likely across kernels/guests.
  - Large feature surface (legacy/scalable/FSTS/PASID/ATS/PRI/IR) increases regression risk across mode combinations.
  - Fault suppression via FPD and recoverable-fault handling can hide issues during debugging.
- **Study notes**:
  - Follow control flow from `vtd_mem_write` (GCMD/CCMD/IOTLB/QI writes) to cache invalidation and replay.
  - Track mode gates first: `dmar_enabled`, `root_scalable`, `fsts`, `pasid`, `caching_mode`.
  - For data path understanding, read in this order: context fetch → PTE walk → IOTLB insert → notifier sync/replay.

## `sources/virtualization-containers/qemu/hw/i386/intel_iommu_accel.c`
- **Purpose**: Optional acceleration layer for VT-d first-stage translation using IOMMUFD nested HWPT attach/detach and host-side PIOTLB invalidation propagation.
- **Important symbols/configuration**:
  - Capability checks: `vtd_check_hiod_accel` (requires IOMMUFD backend, Intel VT-d host type, host FS1GP support, topology constraint).
  - Attachment pipeline: `vtd_propagate_guest_pasid` → `vtd_device_attach_iommufd` / `vtd_device_detach_iommufd`.
  - HWPT management: `vtd_create_fs_hwpt`, `vtd_destroy_old_fs_hwpt`.
  - Host invalidation propagation: `vtd_flush_host_piotlb_all_locked`.
  - Host quirks export: `vtd_get_host_iommu_quirks` + `vtd_iommu_ops_update_accel`.
- **Dependencies**:
  - `system/iommufd.h`, host IOMMU device classes/caps, Intel VT-d vendor cap structs.
  - Main VT-d state structures and PASID entry helpers from `intel_iommu_internal.h`.
- **Integration role**:
  - Invoked by main VT-d code when `x-flts=on` and host device mapping is present.
  - Bridges guest PASID/FST semantics to host HWPT operations and cache invalidation interfaces.
- **Risks**:
  - Host/guest capability mismatch and backend limitations can fail attach/detach at runtime.
  - Lifecycle correctness of `fs_hwpt_id` replacement/free is critical to avoid leaked or stale hwpt IDs.
  - Current invalidation path assumes specific PASID/device conditions (`pasid == PCI_NO_PASID` assertion in flush helper).
- **Study notes**:
  - Verify attach/detach success polarity from called backend APIs (bool/int conventions) when auditing behavior.
  - Compare tracepoints with main file’s PASID cache sync to debug host nesting issues end-to-end.

## `sources/virtualization-containers/qemu/hw/i386/intel_iommu_accel.h`
- **Purpose**: Compile-time interface for VT-d acceleration hooks.
- **Important symbols/configuration**:
  - `#ifdef CONFIG_VTD_ACCEL` real declarations vs stub inlines.
  - Stub behavior: hard-fail for capability check, no-op/neutral returns for other hooks.
- **Dependencies**:
  - Pulls build config via `#include CONFIG_DEVICES`.
  - Depends on VT-d core types (`IntelIOMMUState`, `VTDAddressSpace`, `PCIIOMMUOps`).
- **Integration role**:
  - Keeps `intel_iommu.c` buildable with or without accel support, minimizing `#ifdef` spread in core logic.
- **Risks**:
  - Behavior differences between accel-enabled and stub builds can hide integration bugs until specific build configs are tested.
- **Study notes**:
  - Treat this as feature gate contract; verify all accel call sites remain safe under stub semantics.

## `sources/virtualization-containers/qemu/hw/i386/intel_iommu_internal.h`
- **Purpose**: Internal VT-d spec mapping header: register offsets, bitfields, descriptor layouts, fault codes, translation constants, and shared helper types/macros.
- **Important symbols/configuration**:
  - Register map (`DMAR_*`), capability bits (`VTD_CAP_*`, `VTD_ECAP_*`), invalidation descriptor formats (`VTD_INV_DESC_*`).
  - Fault enum `VTDFaultReason` including scalable-mode/PASID-specific reasons.
  - Context/PASID/paging entry masks and translation helpers (`vtd_pe_get_fspt_base`, `vtd_pe_pgtt_is_*`).
  - Internal structs used as hash keys/info carriers (`vtd_as_key`, `VTDIOTLBPageInvInfo`, `VTDPIOTLBInvInfo`, etc.).
- **Dependencies**:
  - Includes public `hw/i386/intel_iommu.h` and host IOMMU device definitions.
- **Integration role**:
  - Single source of truth for encoding/decoding guest-programmed VT-d structures consumed by both core and accel source files.
- **Risks**:
  - Any macro mismatch with Intel spec or kernel ABI can cause silent mis-emulation.
  - Dense bit manipulation increases risk of off-by-one/field-width errors.
- **Study notes**:
  - Keep this header alongside VT-d spec while reading; most control flow in `.c` files is macro-driven.

## `sources/virtualization-containers/qemu/hw/i386/isapc.c`
- **Purpose**: Machine init for legacy ISA-only PC (`isapc`) without PCI/ACPI, with constrained CPU/memory model.
- **Important symbols/configuration**:
  - `pc_init_isa`: validates/deprecates CPU types, enforces RAM <= 3584 MiB, initializes ISA bus/devices (RTC, DMA, PIC, VGA, IDE, NIC).
  - `isapc_machine_options`: sets machine capabilities (`max_cpus=1`, `pci_enabled=false`, defaults to `486`, `ne2k_isa` NIC).
- **Dependencies**:
  - x86 machine framework (`PCMachineState`, `X86MachineState`), ISA device implementations, optional Xen/KVM paths.
- **Integration role**:
  - Registers `isapc` machine type via `DEFINE_PC_MACHINE`.
- **Risks**:
  - Hard exits (`exit(1)`) on invalid memory are abrupt compared to error propagation.
  - Deprecated CPU flexibility may create inconsistent guest expectations.
- **Study notes**:
  - Good reference for minimal legacy x86 platform wiring in QEMU.

## `sources/virtualization-containers/qemu/hw/i386/meson.build`
- **Purpose**: Build composition for `hw/i386` source set with feature-flag-based inclusion.
- **Important symbols/configuration**:
  - Conditional inclusion: `intel_iommu.c` under `CONFIG_VTD`, `intel_iommu_accel.c` under `CONFIG_VTD_ACCEL`, machine files under `CONFIG_ISAPC`, `CONFIG_MICROVM`, etc.
- **Dependencies**:
  - Meson feature options and generated config symbols.
- **Integration role**:
  - Defines when VT-d core vs accel layers are compiled and linked.
- **Risks**:
  - Misconfigured build flags can silently change runtime feature set (especially accel stubs vs real implementation).
- **Study notes**:
  - Use this file first to map which code paths exist in a given build artifact.

## `sources/virtualization-containers/qemu/hw/i386/microvm-dt.c`
- **Purpose**: Builds a minimal firmware-oriented FDT (`etc/fdt` via fw_cfg) for x86 microvm, mainly to help edk2 discover ECAM/virtio/xhci/selected ISA devices.
- **Important symbols/configuration**:
  - Entry point: `dt_setup_microvm`.
  - Device-node helpers: `dt_add_virtio`, `dt_add_xhci`, `dt_add_pcie`, `dt_add_ioapic`, `dt_add_isa_serial`, `dt_add_isa_rtc`.
  - IRQ wiring helper: `dt_add_microvm_irq` (supports primary/secondary IOAPIC mapping).
  - Debug path can dump `microvm.fdt` and run `dtc`.
- **Dependencies**:
  - QEMU FDT helpers (`system/device_tree.h`), fw_cfg interface, object model dynamic casts, microvm constants/state.
- **Integration role**:
  - Supplements ACPI-based discovery; explicitly firmware-focused and intentionally incomplete for OS consumption.
- **Risks**:
  - Incomplete tree by design (no full CPU/memory/IRQ routing model) can confuse consumers outside intended firmware path.
  - Dynamic device scanning relies on known object types; new device classes may be omitted unless updated.
- **Study notes**:
  - Read together with microvm machine init to see when/where devices are created before FDT generation.

## `sources/virtualization-containers/qemu/hw/i386/microvm-dt.h`
- **Purpose**: Small interface header exposing `dt_setup_microvm`.
- **Important symbols/configuration**:
  - Single API declaration plus `microvm.h` include.
- **Dependencies**:
  - `MicrovmMachineState` definition from `hw/i386/microvm.h`.
- **Integration role**:
  - Connects microvm machine code to FDT generation module.
- **Risks**:
  - None notable beyond normal header/API drift risk.
- **Study notes**:
  - Minimal; main logic is entirely in `microvm-dt.c`.

