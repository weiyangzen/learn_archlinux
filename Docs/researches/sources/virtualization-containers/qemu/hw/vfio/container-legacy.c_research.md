# Research: sources/virtualization-containers/qemu/hw/vfio/container-legacy.c

Source group: `group-036343-382a8e9321bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/vfio/Kconfig`
- **Purpose:** Build-time feature gating for VFIO core and VFIO sub-drivers (PCI, CCW, AP, IGD).
- **Important config symbols:** `VFIO`, `VFIO_PCI`, `VFIO_CCW`, `VFIO_AP`, `VFIO_IGD`.
- **Dependencies:** Linux-only; PCI path depends on `PCI`; CCW/AP depend on `S390_CCW_VIRTIO`; IGD depends on `VFIO_PCI` and defaults on `PC_PCI`.
- **Integration role:** Controls which `hw/vfio/*.c` units are compiled/enabled.
- **Risks:** Wrong platform deps can silently disable functionality (not runtime failure, feature absent).
- **Study notes:** Track with `meson.build` conditions to understand final binary feature matrix.

### `sources/virtualization-containers/qemu/hw/vfio/ap.c`
- **Purpose:** VFIO-backed s390 AP (Adjunct Processor) matrix assignment device.
- **Important symbols/config:** `VFIOAPDevice`, IRQ handlers for `VFIO_AP_REQ_IRQ_INDEX` and `VFIO_AP_CFG_CHG_IRQ_INDEX`, `ap_chsc_sei_nt0_get_event()`.
- **Dependencies:** VFIO core (`vfio-device.h`), s390 AP/CSS subsystems, event notifiers, QOM device lifecycle.
- **Integration role:** Realize attaches VFIO device + optional IRQ notifiers; emits CSS CRWs for AP config changes; supports hot-unplug request IRQ.
- **Risks:** Config-change events are globally queued; accumulation/ordering relies on notifier handling. IRQ notifier registration failures are non-fatal by design.
- **Study notes:** Unmigratable (`.unmigratable = 1`); reset uses `VFIO_DEVICE_RESET` ioctl directly.

### `sources/virtualization-containers/qemu/hw/vfio/ccw.c`
- **Purpose:** VFIO-backed s390 CCW subchannel assignment.
- **Important symbols/config:** `VFIOCCWDevice`, region discovery (`io`, `async_cmd`, `schib`, `crw`), handlers `handle_request/store/clear/halt`, IRQ notifiers (`IO/CRW/REQ`), `force-orb-pfch`.
- **Dependencies:** Linux `vfio_ccw` uAPI, s390 CCW stack (`SubchDev`, `SCHIB`, interrupts), VFIO core.
- **Integration role:** Maps vfio-ccw regions to guest channel semantics; propagates I/O completion and CRWs into CSS interrupt flow.
- **Risks:** Optional regions/IRQs create feature variability; async command fallback to emulation (`-ENOSYS`) changes behavior path.
- **Study notes:** Also unmigratable; mdev-oriented (`vbasedev->mdev = true`), with strict region size sanity checks.

### `sources/virtualization-containers/qemu/hw/vfio/container-legacy.c`
- **Purpose:** Legacy VFIO container/group backend (`/dev/vfio/vfio`, group model, type1/sPAPR iommu).
- **Important symbols/config:** group lifecycle (`vfio_group_get/put`), container connect/disconnect, DMA map/unmap, dirty-page APIs, hot reset (`vfio_legacy_pci_hot_reset`), discard coordination.
- **Dependencies:** Linux VFIO legacy ioctls, KVM VFIO pseudo-device helpers, CPR hooks, listener integration.
- **Integration role:** Core attach path for non-iommufd devices; chooses IOMMU type, sets up listener, registers migration/CPR state, manages shared group/container ownership.
- **Risks:** Complex failure unwinding; discard-disable semantics are subtle; mixed device capabilities in same group can fail attach.
- **Study notes:** Key file for understanding legacy vs iommufd split and CPR container fd persistence.

### `sources/virtualization-containers/qemu/hw/vfio/container.c`
- **Purpose:** Abstract VFIO container base services shared by legacy and iommufd backends.
- **Important symbols/config:** `VFIOAddressSpace` registry, `vfio_container_dma_map/unmap`, dirty tracking arbitration (`devices` vs `iommu`), `vfio_container_query_dirty_bitmap`.
- **Dependencies:** QOM `VFIOContainer` class, memory/ramblock APIs, VFIOIOMMUClass virtual methods.
- **Integration role:** Dispatch layer from generic VFIO logic to backend-specific implementations.
- **Risks:** Dirty-tracking fallback marks full range dirty when unsupported; correctness depends on backend capability flags.
- **Study notes:** Tracks global reset callback registration based on whether any VFIO address space exists.

### `sources/virtualization-containers/qemu/hw/vfio/cpr-iommufd.c`
- **Purpose:** CPR (checkpoint/restart) state plumbing for iommufd-backed VFIO devices.
- **Important symbols/config:** `CprVFIODevice`, `vmstate_cpr_vfio_devices`, save/load of `{name,devid,ioas_id,hwpt_id}`, iommufd change-process VMState hooks.
- **Dependencies:** migration/CPR framework, iommufd backend change-process capability.
- **Integration role:** Preserves VFIO/iommufd identity across CPR and restores FDs/device binding metadata.
- **Risks:** If backend lacks `IOMMU_IOAS_CHANGE_PROCESS`, CPR transfer/exec is blocked.
- **Study notes:** Device registration is conditional on outgoing CPR; incoming path asserts saved device presence.

### `sources/virtualization-containers/qemu/hw/vfio/cpr-legacy.c`
- **Purpose:** CPR support for legacy VFIO containers.
- **Important symbols/config:** `vfio_dma_unmap_vaddr_all`, CPR-specific `dma_map` override, fail notifier recovery remap logic, container match/de-dup by underlying device.
- **Dependencies:** VFIO legacy uAPI extensions (`VFIO_UPDATE_VADDR`, `VFIO_UNMAP_ALL`), migration notifier framework, listener replay.
- **Integration role:** Handles old/new QEMU processes where virtual addresses change and must be re-associated with existing IOVA mappings.
- **Risks:** Legacy kernels/QEMU quirks around partial `UNMAP_FLAG_VADDR` success require recovery paths; CPR may be blocked by missing kernel extensions.
- **Study notes:** Includes helper path for restoring GIOMMU and RamDiscard mappings after partial failures.

### `sources/virtualization-containers/qemu/hw/vfio/cpr.c`
- **Purpose:** Common VFIO CPR logic, especially PCI interrupt/vector preservation and migration notifiers.
- **Important symbols/config:** reboot notifier (`runstate suspended` requirement), vector fd save/load/delete helpers, `vfio_cpr_pci_vmstate`, KVM close notifier.
- **Dependencies:** PCI/MSI/MSI-X code, migration events, KVM IRQFD wiring.
- **Integration role:** Ensures interrupt delivery state survives CPR handoff and reconnects IRQ handlers on load/failure.
- **Risks:** Incorrect notifier sequencing can leave IRQ routing detached; strict runstate gating for cpr-reboot.
- **Study notes:** `MIG_EVENT_SETUP/FAILED` paths are critical for detach/reattach correctness.

### `sources/virtualization-containers/qemu/hw/vfio/device.c`
- **Purpose:** VFIO device core lifecycle/utilities independent of specific bus backend.
- **Important symbols/config:** global `vfio_device_list`, reset handler, IRQ setup helpers, region/IRQ info caching, name/fd handling, attach/detach dispatch by backend type.
- **Dependencies:** VFIO IO ops abstraction, migration blockers, PCI-specific helpers for some paths.
- **Integration role:** Central API used by PCI/CCW/AP/iommufd/legacy paths for common device prep and teardown.
- **Risks:** Region cache lifecycle and optional region-fd handling must stay consistent; FD-passing without iommufd is explicitly blocked.
- **Study notes:** `vfio_device_prepare/unprepare` is the key boundary for entering/leaving global/container lists.

### `sources/virtualization-containers/qemu/hw/vfio/display.c`
- **Purpose:** Display path for VFIO PCI vGPU/mdev devices (dmabuf or region-based scanout) plus EDID handling.
- **Important symbols/config:** EDID region support, dmabuf cache (`VFIODMABuf`), `vfio_display_probe()`, graphic ops for dmabuf/region modes, `vfio_display_vmstate` for RAMFB.
- **Dependencies:** VFIO GFX ioctls, QEMU console/GL, EDID generator, optional ramfb.
- **Integration role:** Bridges host vGPU planes to guest-visible QEMU display output and UI-driven EDID changes.
- **Risks:** OpenGL requirement for dmabuf mode; frequent plane changes require careful buffer lifecycle to avoid stale fd/resource churn.
- **Study notes:** Probe order prefers dmabuf, then region fallback; auto display mode may treat missing support as non-error.

### `sources/virtualization-containers/qemu/hw/vfio/helpers.c`
- **Purpose:** Low-level VFIO helpers for bitmap allocation and capability parsing.
- **Important symbols/config:** `vfio_bitmap_alloc`, `vfio_get_*_cap`, `vfio_get_info_dma_avail`, `vfio_get_device_info`.
- **Dependencies:** VFIO capability layouts in Linux headers; host page-size alignment.
- **Integration role:** Shared utility layer consumed by container/device/listener backends.
- **Risks:** Capability walking relies on kernel-provided linked offsets; malformed data would propagate failures.
- **Study notes:** Small but central for dirty bitmap and capability-dependent behavior.

### `sources/virtualization-containers/qemu/hw/vfio/igd-stubs.c`
- **Purpose:** Stubbed IGD quirk hooks when IGD support is not compiled/enabled.
- **Important symbols/config:** `vfio_probe_igd_bar0_quirk()` no-op, `vfio_probe_igd_config_quirk()` always true.
- **Dependencies:** PCI quirk hook signatures only.
- **Integration role:** Keeps call sites link-safe without IGD feature code.
- **Risks:** None runtime beyond missing IGD-specific behavior by design.
- **Study notes:** Paired with `CONFIG_VFIO_IGD` selection in build.

### `sources/virtualization-containers/qemu/hw/vfio/igd.c`
- **Purpose:** Intel IGD passthrough quirks (legacy mode, OpRegion, LPC/host bridge ID mirroring, GMS/BDSM handling, BAR0 mirrors).
- **Important symbols/config:** `igd_gen()`, `vfio_pci_igd_*` helpers, legacy-mode heuristics, `x-igd-legacy-mode`, `x-igd-gms`, fw_cfg files `etc/igd-opregion` and `etc/igd-bdsm-size`.
- **Dependencies:** VFIO vendor regions, PCI topology assumptions, machine family checks (`pc_piix`), firmware fw_cfg support.
- **Integration role:** Converts raw passthrough into guest-compatible IGD behavior, especially legacy VGA/BIOS paths.
- **Risks:** Highly platform-specific; hotplug limitations; partial compatibility intentionally tolerated in auto legacy mode.
- **Study notes:** Distinguishes physical IGD vs mdev/KVMGT handling; many quirks gated by generation and placement (00:02.0).

### `sources/virtualization-containers/qemu/hw/vfio/iommufd-stubs.c`
- **Purpose:** Stub vmstate definition when `CONFIG_IOMMUFD` is disabled.
- **Important symbols/config:** empty `vmstate_cpr_vfio_devices`.
- **Dependencies:** migration CPR symbols only.
- **Integration role:** Provides link-time compatibility for CPR references without iommufd backend.
- **Risks:** No functional iommufd CPR behavior in stub mode.
- **Study notes:** Build fallback counterpart of `cpr-iommufd.c`.

### `sources/virtualization-containers/qemu/hw/vfio/iommufd.c`
- **Purpose:** VFIO backend using iommufd cdev model (`/dev/vfio/devices/*`) and IOAS/HWPT management.
- **Important symbols/config:** attach flow (`iommufd_cdev_attach`), bind to iommufd (`VFIO_DEVICE_BIND_IOMMUFD`), auto-domain/HWPT allocation, dirty tracking via hwpt, hot reset path by `devid`, HostIOMMUDevice iommufd class.
- **Dependencies:** Linux iommufd + vfio cdev uAPIs, iommufd backend object, listener, CPR integration.
- **Integration role:** Modern alternative to group/container legacy backend; supports nesting/dirty tracking capabilities per hardware domain.
- **Risks:** Complex attach/reuse logic with CPR and compatible HWPT matching; discard-disable and listener ordering must remain consistent.
- **Study notes:** Strongly capability-driven (device info, vendor caps, hw flags), and mdevs bypass auto-domain path.

### `sources/virtualization-containers/qemu/hw/vfio/kvm-helpers.c`
- **Purpose:** KVM VFIO pseudo-device lifecycle and VFIO fd registration helpers.
- **Important symbols/config:** global `vfio_kvm_device_fd`, add/del fd ioctls (`KVM_DEV_VFIO_FILE_ADD/DEL`), VMFD-change rebind notifier.
- **Dependencies:** KVM device API, VMFD change notifier framework.
- **Integration role:** Lets KVM track VFIO devices for interrupt/memory interactions; rebinds after confidential-VM VMFD changes.
- **Risks:** Rebind path failure can desync KVM VFIO device from active vfio fds.
- **Study notes:** Maintains its own list of vfio fds to rebuild state on VMFD replacement.

### `sources/virtualization-containers/qemu/hw/vfio/kvm-spapr.c`
- **Purpose:** sPAPR-specific KVM/VFIO hookup for TCE tables.
- **Important symbols/config:** `vfio_spapr_kvm_attach_tce()`, `KVM_DEV_VFIO_GROUP_SET_SPAPR_TCE`.
- **Dependencies:** sPAPR IOMMU attribute `IOMMU_ATTR_SPAPR_TCE_FD`, KVM VFIO pseudo-device fd.
- **Integration role:** Associates each VFIO group with the guest TCE table fd under pseries.
- **Risks:** Fails per-group attach if KVM device attr call fails.
- **Study notes:** Used only in KVM+pseries builds.

### `sources/virtualization-containers/qemu/hw/vfio/kvm-spapr.h`
- **Purpose:** Header declaration for sPAPR KVM VFIO attach helper.
- **Important symbols/config:** prototype for `vfio_spapr_kvm_attach_tce`.
- **Dependencies:** VFIO container and `Error` types.
- **Integration role:** Interface boundary for spapr-specific integration.
- **Risks:** None beyond signature drift.
- **Study notes:** Minimal API-only file.

### `sources/virtualization-containers/qemu/hw/vfio/kvm-stubs.c`
- **Purpose:** Non-KVM stubs for KVM helper interfaces.
- **Important symbols/config:** no-op close/add/del fd; `vfio_spapr_kvm_attach_tce` asserts unreachable.
- **Dependencies:** Stub linkage only.
- **Integration role:** Keeps non-KVM builds compiling while preventing accidental runtime use of KVM-only paths.
- **Risks:** Unexpected invocation of sPAPR helper in non-KVM build is fatal (`g_assert_not_reached`).
- **Study notes:** Matches `meson.build` conditional inclusion.

### `sources/virtualization-containers/qemu/hw/vfio/listener.c`
- **Purpose:** VFIO memory listener: maps/unmaps RAM and IOMMU translations into VFIO DMA, and orchestrates dirty tracking sync.
- **Important symbols/config:** `vfio_container_region_add/del`, GIOMMU notifier path, RamDiscard listener path, dirty tracking start/stop/log_sync logic, section filtering/alignment checks.
- **Dependencies:** QEMU memory API/listeners/IOMMU notifiers, VFIO container ops, migration dirty tracking, KVM memslot assumptions for warnings.
- **Integration role:** Core runtime bridge between QEMU address-space changes and host IOMMU mappings.
- **Risks:** Runtime map/unmap failures after init escalate to `hw_error`; misalignment and special memory-region cases can skip mappings.
- **Study notes:** Critical file for migration correctness and vIOMMU behavior; includes nuanced handling for readonly and discard-managed memory.

### `sources/virtualization-containers/qemu/hw/vfio/meson.build`
- **Purpose:** Build wiring for VFIO subsystem source sets and stubs.
- **Important symbols/config:** `vfio_ss`, `stub_ss`, `system_ss`; conditionals on `CONFIG_VFIO`, `CONFIG_VFIO_PCI`, `CONFIG_VFIO_CCW`, `CONFIG_VFIO_AP`, `CONFIG_VFIO_IGD`, `CONFIG_IOMMUFD`, `CONFIG_KVM`, `CONFIG_PSERIES`.
- **Dependencies:** Meson feature flags from QEMU configure.
- **Integration role:** Defines exactly which backend/quirk/stub files land in a given build.
- **Risks:** Misconfigured feature flags can compile stubs instead of real implementations (or vice versa).
- **Study notes:** Cross-check with `Kconfig` to understand compile-time vs config-time feature availability.

