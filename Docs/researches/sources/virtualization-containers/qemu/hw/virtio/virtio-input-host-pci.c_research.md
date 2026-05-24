# Research: sources/virtualization-containers/qemu/hw/virtio/virtio-input-host-pci.c

Source group: `group-036349-2bd38bd05ecc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-balloon.c`
- **Purpose:** Full virtio-balloon device implementation: inflate/deflate, guest stats polling, free-page hinting, page reporting, migration/reset integration.
- **Important symbols/config:** `BALLOON_PAGE_SIZE`; `PartiallyBalloonedPage`; feature gates `VIRTIO_BALLOON_F_STATS_VQ`, `..._FREE_PAGE_HINT`, `..._PAGE_POISON`, `..._REPORTING`; properties `deflate-on-oom`, `free-page-hint`, `page-poison`, `free-page-reporting`, `iothread`.
- **Dependencies:** RAM discard (`ram_block_discard_range`), madvise, virtqueue/virtio core, migration notifiers (`PRECOPY_NOTIFY_*`), QAPI balloon events, timers/BH, resettable framework.
- **Integration role:** Connects guest balloon protocol to host memory reclamation and migration optimizations; exposes QOM properties (`guest-stats`, polling interval).
- **Risks:** Discard failures are non-fatal (can reduce reclaim efficiency); backing page sizes >4KiB use partial tracking with reliability warning; inhibition logic during postcopy/bg snapshot is critical; free-page hint state machine + iothread locking is subtle.
- **Study notes:** Trace `virtio_balloon_handle_output`, `virtio_balloon_receive_stats`, and precopy notifier callbacks together; understand config-size compatibility quirks and vmstate subsections.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-blk-pci.c`
- **Purpose:** PCI transport wrapper for virtio-blk device.
- **Important symbols/config:** `VirtIOBlkPCI`; properties `class`, `ioeventfd`, `vectors`; auto queue count via `virtio_pci_optimal_num_queues(0)`.
- **Dependencies:** `virtio-blk` core device, virtio-pci framework, PCI class/vendor IDs.
- **Integration role:** Realize-time glue that sets queue/vector defaults and realizes embedded `VirtIOBlock` on virtio PCI bus.
- **Risks:** Queue/vector defaults impact MSI-X scaling; behavior differs if caller sets explicit `num_queues`/`vectors`.
- **Study notes:** Compare with other `*-pci.c` wrappers to see common pattern (`virtio_instance_init_common`, type registration).

## `sources/virtualization-containers/qemu/hw/virtio/virtio-bus.c`
- **Purpose:** Generic virtio bus core helpers (plug/unplug lifecycle, config access, ioeventfd ownership, notifier setup).
- **Important symbols/config:** `virtio_bus_device_plugged`, `virtio_bus_start_ioeventfd`, `virtio_bus_set_host_notifier`; `ioeventfd_grabbed/ioeventfd_started`; IOMMU feature handling.
- **Dependencies:** Virtio device class hooks, bus class hooks, event notifiers, global address space.
- **Integration role:** Central transport-agnostic mediation layer used by PCI/MMIO/etc. virtio buses.
- **Risks:** IOMMU platform negotiation mismatch can hard-fail device; incorrect grab/release sequencing can break ioeventfd/vhost acceleration; host notifier cleanup must follow assign failures.
- **Study notes:** Follow plug sequence ordering (`pre_plugged` -> feature calc -> `device_plugged`) and how DMA AS is chosen.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-config-io.c`
- **Purpose:** Common config-space read/write helpers for legacy and modern virtio transports.
- **Important symbols/config:** `virtio_config_read*`/`write*` and `virtio_config_modern_*`; bounds check against `vdev->config_len`.
- **Dependencies:** Virtio device class `get_config`/`set_config`; endian helpers (`ld*_p`, `ld*_le_p`).
- **Integration role:** Uniform config access path used by transport backends.
- **Risks:** `set_config` is optional; out-of-range reads return `-1` sentinel, writes silently drop.
- **Study notes:** Legacy uses host/transport-native accessors; modern explicitly uses LE accessors.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-crypto-pci.c`
- **Purpose:** PCI wrapper for virtio-crypto.
- **Important symbols/config:** `VirtIOCryptoPCI`; properties `ioeventfd`, `vectors=2`; forces virtio 1.0 mode.
- **Dependencies:** `virtio-crypto` core device, virtio-pci framework.
- **Integration role:** Validates `cryptodev` presence and realizes backend device through PCI transport.
- **Risks:** Missing `cryptodev` is hard error; transport is modern-only (`virtio_pci_force_virtio_1`).
- **Study notes:** Minimal wrapper; real complexity is in `virtio-crypto.c`.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-crypto.c`
- **Purpose:** Core virtio-crypto device logic, request parsing, session lifecycle, async backend dispatch, vhost integration.
- **Important symbols/config:** `VirtIOCryptoReq`, `VirtIOCryptoSessionReq`; control/data queue handlers; supported ops focus on cipher/chaining and akcipher; config from backend limits (`max_*_key_len`, `max_size`).
- **Dependencies:** cryptodev backend API (`cryptodev_backend_*`), vhost-crypto hooks, virtqueue/iov helpers, VM run-state checks.
- **Integration role:** Bridges guest virtio-crypto protocol to software/vhost backend engines and reports completion to guest.
- **Risks:** Many error paths around scatter-gather parsing and length checks; unsupported opcode matrix returns NOTSUPP but malformed buffers can detach elements; unmigratable VMState (`.unmigratable = 1`) has operational impact.
- **Study notes:** Read flow in order: ctrl session creation/destruction, data request parsing, callback completion shaping of inhdr/status.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-hmp-cmds.c`
- **Purpose:** Human Monitor (HMP) commands for virtio/vhost introspection.
- **Important symbols/config:** `hmp_virtio_query`, `hmp_virtio_status`, `hmp_virtio_queue_status`, `hmp_vhost_queue_status`, `hmp_virtio_queue_element`.
- **Dependencies:** QMP query backends (`qmp_x_query_virtio*`), QAPI-generated structs/lists, monitor output helpers.
- **Integration role:** CLI diagnostics surface for runtime virtio state.
- **Risks:** Mostly presentation layer; correctness depends on QMP backend data model stability.
- **Study notes:** Good entry point for discovering what runtime fields virtio core exposes.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-input-host-pci.c`
- **Purpose:** PCI wrapper for `virtio-input-host`.
- **Important symbols/config:** `TYPE_VIRTIO_INPUT_HOST_PCI`; parent type `TYPE_VIRTIO_INPUT_PCI`.
- **Dependencies:** virtio-input core types + virtio-pci registration.
- **Integration role:** Instantiates host-input variant on top of common virtio input PCI base.
- **Risks:** Very thin; behavior is inherited from parent/input core.
- **Study notes:** Useful as type-composition example.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-input-pci.c`
- **Purpose:** PCI transport hierarchy for virtio input devices (keyboard/mouse/tablet/multitouch/HID base).
- **Important symbols/config:** Abstract `TYPE_VIRTIO_INPUT_PCI`, `TYPE_VIRTIO_INPUT_HID_PCI`; concrete device type infos; `vectors=2`; force virtio 1.0.
- **Dependencies:** virtio-input core device types; virtio-pci framework; PCI class IDs.
- **Integration role:** Registers multiple PCI-exposed input device flavors with shared wrapper logic.
- **Risks:** Mostly classification/wiring risk (wrong class IDs/types), not algorithmic.
- **Study notes:** See how one abstract PCI wrapper fans out to multiple concrete QOM types.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-iommu-pci.c`
- **Purpose:** PCI wrapper for virtio-iommu with machine integration constraints.
- **Important symbols/config:** Property array `reserved-regions`; validates region types (`RESERVED`/`MSI`); must attach to root PCI bus; `hotpluggable=false`.
- **Dependencies:** virtio-iommu core, board hotplug handler APIs, PCI bus topology checks.
- **Integration role:** Enforces platform constraints before realizing virtio-iommu core.
- **Risks:** Misconfiguration fails realize early (no hotplug handler, non-root bus, bad reserved-region type).
- **Study notes:** Understand `primary-bus` link setup; core logic is in `virtio-iommu.c`.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-iommu.c`
- **Purpose:** Full virtio-iommu implementation: domain/endpoint management, map/unmap/probe commands, DMA translation, fault queue reporting, migration/reset support.
- **Important symbols/config:** `VirtIOIOMMUDomain`, `VirtIOIOMMUEndpoint`, mapping interval tree (`interval_cmp`); request handlers `ATTACH/DETACH/MAP/UNMAP/PROBE`; properties `boot-bypass`, `granule`, `aw-bits`, `primary-bus`.
- **Dependencies:** PCI IOMMU ops (`pci_setup_iommu`), `IOMMUMemoryRegion` callbacks (`translate/replay/notify_flag_changed`), host IOMMU-device integration (IOVA ranges/page-size mask), event virtqueue for faults.
- **Integration role:** Provides virtual IOMMU address spaces per PCI endpoint and coordinates with guest driver + host-side constraints.
- **Risks:** High state complexity (mutex, dynamic endpoint/domain trees, migration reconstruction); no dev-iotlb unmap notifier support; mapping overlap/range handling must stay exact to avoid stale translations/fault storms.
- **Study notes:** Track lifecycle: realize -> reset-exit tree init -> command processing -> translate path -> migration post-load reconstruction.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-md-pci.c`
- **Purpose:** Abstract helper for virtio-based memory PCI devices, handling generic plug/unplug choreography.
- **Important symbols/config:** `virtio_md_pci_pre_plug/plug/unplug_request/unplug`; class hook `unplug_request_check`.
- **Dependencies:** `MemoryDevice` API, `HotplugHandler` API, qdev lifecycle.
- **Integration role:** Shared policy layer used by concrete devices like virtio-mem-pci.
- **Risks:** Ordering/rollback correctness on hotplug failure paths is critical; bus without hotplug handler limits operations.
- **Study notes:** Read with `virtio-md-stubs.c` for feature-disabled behavior.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-md-stubs.c`
- **Purpose:** Stub implementations when virtio memory-device support is unavailable.
- **Important symbols/config:** Same API surface as `virtio-md-pci.c`, all functions return `error_setg(...not supported...)`.
- **Dependencies:** Error/QAPI framework only.
- **Integration role:** Link-time fallback preserving interfaces.
- **Risks:** None beyond expected unsupported behavior.
- **Study notes:** Build-configuration guard companion file.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-mem-pci.c`
- **Purpose:** PCI wrapper for virtio-mem plus `MemoryDevice` and `VirtIOMDPCI` integration.
- **Important symbols/config:** Realize sets vectors/virtio1; forwards memory-device ops (`get_addr`, `set_addr`, memslot decisions, plugged size, min alignment); size-change notifier emits `MEMORY_DEVICE_SIZE_CHANGE`.
- **Dependencies:** `virtio-mem` core class hooks, machine/memory hotplug APIs, QAPI events.
- **Integration role:** Exposes virtio-mem as a hotpluggable PCI memory device and bridges to generic memory-device management.
- **Risks:** Requested-size property blocked during pending unplug; notifier lifetime assumes child/core co-lifetime.
- **Study notes:** Track delegation points into `VirtIOMEMClass` methods for actual policy.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-mem-pci.h`
- **Purpose:** Type declaration/header for virtio-mem PCI wrapper.
- **Important symbols/config:** `TYPE_VIRTIO_MEM_PCI`, `VirtIOMEMPCI` struct (`VirtIOMDPCI` parent + `VirtIOMEM vdev` + `Notifier`).
- **Dependencies:** `virtio-md-pci.h`, `virtio-mem.h`, QOM macros.
- **Integration role:** Shared interface contract for wrapper implementation/users.
- **Risks:** Minimal; structural mismatch would break object layout.
- **Study notes:** Confirms composition pattern used by many virtio PCI wrappers.

## `sources/virtualization-containers/qemu/hw/virtio/virtio-mem.c`
- **Purpose:** Core virtio-mem device: block-level plug/unplug protocol, RAM discard coordination, migration compatibility, dynamic memslot optimization, reset semantics.
- **Important symbols/config:** Block bitmap state machine; request handlers (`PLUG`, `UNPLUG`, `UNPLUG_ALL`, `STATE`); properties (`memdev`, `addr`, `requested-size`, `block-size`, `prealloc`, `dynamic-memslots`, `early-migration`, `unplugged-inaccessible`); RamDiscardManager interface methods.
- **Dependencies:** RAM backend/discard (`ram_block_discard_range`), migration states (pre/post/early setup, postcopy), NUMA/ACPI, resettable subsystem, memory listeners/notifiers.
- **Integration role:** Main balloon-like memory hotplug engine exposed to guests; coordinates guest-driven memory sizing with host backend allocation/discard and migration.
- **Risks:** Very high behavioral coupling with migration/postcopy/prealloc; alignment and backend-type constraints are strict; dynamic memslot activation/deactivation must stay consistent with listener replay and bitmap state.
- **Study notes:** Start with realize-time validation and property normalization, then follow request path to `virtio_mem_set_block_state`, then migration (`vmstate_virtio_mem_device[_early]`) and dedicated system-reset object behavior.

