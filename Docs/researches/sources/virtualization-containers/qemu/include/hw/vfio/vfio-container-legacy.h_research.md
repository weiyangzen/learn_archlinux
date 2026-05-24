# Research: sources/virtualization-containers/qemu/include/hw/vfio/vfio-container-legacy.h

Source group: `group-036428-903d125d1e88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/vfio/vfio-container-legacy.h`
- **Purpose:** Declares the legacy VFIO container backend data structures layered on top of generic `VFIOContainer`.
- **Important symbols/config:**
  - `OBJECT_DECLARE_SIMPLE_TYPE(VFIOLegacyContainer, VFIO_IOMMU_LEGACY)` ties this to the `vfio-iommu-legacy` QOM type.
  - `VFIOGroup`: owns group FD/id, back-pointer to legacy container, per-group device list, and `ram_block_discard_allowed`.
  - `VFIOLegacyContainer`: has `/dev/vfio/vfio` fd, `iommu_type`, `unmap_all_supported`, group list, and embedded `VFIOContainerCPR`.
- **Dependencies:** Includes base container API (`vfio-container.h`) and CPR API (`vfio-cpr.h`); uses QLIST and QOM object model.
- **Integration role:** Specializes the base container for classic VFIO group/container model, including group tracking and CPR state at container scope.
- **Risks:** Multi-list linkage (`next`, `container_next`) and raw fd lifecycle can drift if attach/detach/error paths are inconsistent; `unmap_all_supported` capability mismatch can affect teardown behavior.
- **Study notes:** Follow implementations of group attach/detach and CPR register/unregister to understand ownership and cleanup guarantees.

### `sources/virtualization-containers/qemu/include/hw/vfio/vfio-container.h`
- **Purpose:** Core abstract interface for VFIO IOMMU container backends (legacy, sPAPR, iommufd, user).
- **Important symbols/config:**
  - `VFIOContainer`: shared state for memory listener, dirty tracking, page sizes, mappings limits, device/guest-IOMMU/discard listener lists, IOVA ranges, CPR notifier, `bypass_ro`.
  - `VFIOIOMMUClass`: virtual methods for setup, DMA map/unmap, device attach/detach, dirty bitmap/query, hot reset, window management, release.
  - Type names: `TYPE_VFIO_IOMMU`, plus backend-specific suffix constants.
  - APIs for address-space lifecycle, DMA map/unmap wrappers, dirty tracking controls/query, IOVA range query.
- **Dependencies:** `system/memory.h` primitives (`AddressSpace`, `MemoryListener`, `IOMMUNotifier`, `MemoryRegionSection`), QOM classing.
- **Integration role:** This is the VFIO backend contract between upper VFIO device logic and backend-specific IOMMU/container implementations.
- **Risks:** Large callback surface means backend inconsistency is a major regression vector; dirty-tracking state spans container/device and uses BQL assumptions; mapping semantics depend on backend honoring readonly and range constraints.
- **Study notes:** Trace wrapper functions to concrete class ops to see error translation and locking assumptions (especially memory listener transaction hooks).

### `sources/virtualization-containers/qemu/include/hw/vfio/vfio-cpr.h`
- **Purpose:** Declares CPR (checkpoint/restart or coordinated migration state replay) hooks for VFIO containers/devices, including legacy and iommufd paths.
- **Important symbols/config:**
  - `VFIOContainerCPR`, `VFIODeviceCPR`, `VFIOPCICPR` hold blockers/notifiers and restored identifiers (`hwpt_id`, `ioas_id`).
  - Registration APIs for legacy/iommufd containers and iommufd backend.
  - Device lifecycle hooks: register/unregister/load device CPR state.
  - Helpers for group device fd lookup, container/group matching, guest-IOMMU remap, RAM-discard replay, vector FD save/load/delete.
  - Exported VMState descriptions: `vfio_cpr_pci_vmstate`, `vmstate_cpr_vfio_devices`.
- **Dependencies:** Migration/event APIs (`migration/misc.h`), memory APIs, VFIO container/device types.
- **Integration role:** Bridges VFIO runtime objects with migration/transfer phases and state reconstitution, including interrupt vector fd persistence.
- **Risks:** CPR blockers/notifiers can deadlock migration flows if not symmetrically registered/unregistered; stale fd/id replay is high impact; mixed legacy+iommufd paths increase divergence risk.
- **Study notes:** Map each register API to its unregister pair and identify exactly when transfer/reboot notifiers fire in migration timeline.

### `sources/virtualization-containers/qemu/include/hw/vfio/vfio-device.h`
- **Purpose:** Main VFIO device abstraction: device state, ops tables, IRQ/region helpers, attach/detach, migration-related controls.
- **Important symbols/config:**
  - `VFIODevice` fields span identity (`name`, `sysfsdev`), fd/type, reset flags, migration knobs (`enable_migration`, multifd, dirty tracking toggles), container/group links, iommufd/hwpt integration, region metadata/fds, CPR payload.
  - `VFIODeviceOps`: device-family behaviors (reset, object access, save/load config).
  - `VFIODeviceIOOps` (`CONFIG_LINUX`): backend I/O transport abstraction (`ioctl`-style or vfio-user-like), with capabilities and region/IRQ read-write/info hooks.
  - Utility macros `strreaderror` / `strwriteerror`.
  - APIs for IRQ programming, attach by iommu type, region/feature queries, host-IOMMU quirks, naming/fd init.
- **Dependencies:** Linux VFIO UAPI when enabled, memory/system headers, container/CPR headers, host IOMMU + iommufd types.
- **Integration role:** Central glue between QEMU device models and VFIO backends; consumes container interface and exposes per-device operations used across PCI/CCW/AP paths.
- **Risks:** Very stateful struct with many feature flags can produce subtle invalid combinations; cached region info/fd handling must match backend semantics; migration and dirty tracking split across container/device can desync.
- **Study notes:** Build a field-to-lifecycle map (init, attach, realize, migration start/stop, detach) to understand which booleans are authoritative vs derived.

### `sources/virtualization-containers/qemu/include/hw/vfio/vfio-migration.h`
- **Purpose:** Tiny public interface for VFIO migration activity/byte counters.
- **Important symbols/config:** `vfio_migration_active()`, `vfio_migration_bytes_transferred()`, `vfio_migration_reset_bytes_transferred()`.
- **Dependencies:** None explicit in header; intended as lightweight query/reset API.
- **Integration role:** Provides global migration telemetry hooks likely consumed by migration reporting/control paths.
- **Risks:** Global counters/activity checks can become inaccurate under concurrent device migration unless updates are carefully synchronized in implementation.
- **Study notes:** Locate counter update sites to verify whether bytes include pre-copy only or all phases and whether reset is per-migration-session or global.

