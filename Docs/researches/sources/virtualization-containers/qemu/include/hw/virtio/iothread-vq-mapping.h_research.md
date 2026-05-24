# Research: sources/virtualization-containers/qemu/include/hw/virtio/iothread-vq-mapping.h

Source group: `group-036429-3ec75d1f83f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/virtio/cbor-helpers.h`
- **Purpose:** CBOR utility API to simplify building maps/arrays and typed key-value entries for virtio-related payloads.
- **Important symbols/config:** `qemu_cbor_map_add`, `qemu_cbor_array_push`, typed helpers for bool/u8/u64/string/null/bytes and nested map creation.
- **Dependencies:** `cbor.h` (`cbor_item_t` ownership/lifetime semantics are external).
- **Integration role:** Shared helper layer for device code that serializes structured data into CBOR.
- **Risks/study notes:** Error handling is bool-only; review implementation for refcount/ownership of created CBOR items and partial-build cleanup paths.

## `sources/virtualization-containers/qemu/include/hw/virtio/iothread-vq-mapping.h`
- **Purpose:** Applies user-provided virtqueue→IOThread mapping and manages acquired references.
- **Important symbols/config:** `iothread_vq_mapping_apply`, `iothread_vq_mapping_cleanup`, `IOThreadVirtQueueMappingList`, `AioContext **`.
- **Dependencies:** QAPI types (`qapi-types-virtio.h`), `Error **`.
- **Integration role:** Used by multiqueue virtio devices (e.g., blk/scsi) to place queue processing on chosen AioContexts.
- **Risks/study notes:** Must call cleanup after successful apply; mapping bounds vs `num_queues` is a key validation path.

## `sources/virtualization-containers/qemu/include/hw/virtio/vdpa-dev.h`
- **Purpose:** QOM device state for a vhost-vdpa-backed virtio device.
- **Important symbols/config:** `TYPE_VHOST_VDPA_DEVICE`, `VhostVdpaDevice` fields (`vhostfd`, `vdev_id`, `num_queues`, `dev`, `vdpa`, `virtqs`, `config`, `post_init` hook).
- **Dependencies:** `vhost.h`, `vhost-vdpa.h`, QOM.
- **Integration role:** Concrete device wrapper around shared vhost/vDPA plumbing.
- **Risks/study notes:** Several lifecycle-sensitive fields (`started`, fds, `config` buffer, `virtqs` allocation) require strict init/teardown ordering.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-backend.h`
- **Purpose:** Backend abstraction contract for kernel vhost, vhost-user, and vDPA implementations.
- **Important symbols/config:** `VhostBackendType`, migration/state enums, large function-pointer table `VhostOps`, helper APIs for device IOTLB and GPU shared-object ops.
- **Dependencies:** many forward-declared vhost structs, memory subsystem types.
- **Integration role:** Core polymorphic interface consumed by generic `vhost_dev` code.
- **Risks/study notes:** Very wide API surface; missing/partial ops per backend must be consistently guarded by callers.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-scsi-common.h`
- **Purpose:** Shared base state/operations for kernel-vhost-scsi and vhost-user-scsi devices.
- **Important symbols/config:** `VHostSCSICommon` (`dev`, feature bits, addressing fields, migratability, inflight), start/stop/config/feature/fw-path functions.
- **Dependencies:** `virtio-scsi.h`, `vhost.h`, fw-path provider.
- **Integration role:** Common logic reuse across two scsi transport backends.
- **Risks/study notes:** `migration_blocker` + `migratable` imply explicit migration capability gating; inflight handling is critical during migration.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-scsi.h`
- **Purpose:** Kernel vhost-scsi device type definition.
- **Important symbols/config:** fixed queue enum (`CONTROL`, `EVENT`), `VHostSCSI` embedding `VHostSCSICommon`.
- **Dependencies:** `vhost-scsi-common.h`.
- **Integration role:** Thin specialization point over shared base.
- **Risks/study notes:** Most behavior is in common/implementation files; queue numbering must remain consistent with transport/guest expectations.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-base.h`
- **Purpose:** Generic reusable base for simple vhost-user virtio devices.
- **Important symbols/config:** `VHostUserBase` properties (`chardev`, `virtio_id`, `num_vqs`, `vq_size`, `config_size`) and runtime state (`vhost_user`, `vhost_dev`, `vqs`, `connected`), class stores `parent_realize`.
- **Dependencies:** `vhost.h`, `vhost-user.h`.
- **Integration role:** Reduces duplicated connect/start boilerplate for many small vhost-user device types.
- **Risks/study notes:** Proper sequencing of chardev connection vs realize/start is central; queue count/size validation must honor `VIRTIO_QUEUE_MAX`.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-blk.h`
- **Purpose:** vhost-user block device state.
- **Important symbols/config:** block config `virtio_blk_config`, queue sizing, `connected` vs `started_vu` phase split, inflight migration flags.
- **Dependencies:** virtio-blk headers, chardev, vhost/vhost-user.
- **Integration role:** User-space backend alternative for virtio-blk with migration-related extensions.
- **Risks/study notes:** Two-phase state machine is easy to misuse; `skip_get_vring_base_on_force_shutdown` affects shutdown semantics.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-fs.h`
- **Purpose:** vhost-user virtio-fs device definition.
- **Important symbols/config:** `VHostUserFSConf` (`tag`, queue counts/sizes, chardev), `req_vqs`, `hiprio_vq`, `bootindex`.
- **Dependencies:** virtio/vhost/vhost-user, chardev.
- **Integration role:** Front-end device shell for virtio-fs daemon backend.
- **Risks/study notes:** Queue topology (hiprio + request queues) is protocol-sensitive; config tag lifetime/validation is important.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-gpio.h`
- **Purpose:** vhost-user GPIO device type.
- **Important symbols/config:** `VHostUserGPIO` inherits `VHostUserBase`.
- **Dependencies:** `vhost-user-base.h`.
- **Integration role:** Minimal specialization with base-provided lifecycle.
- **Risks/study notes:** Behavior depends almost entirely on implementation + base class config defaults.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-i2c.h`
- **Purpose:** vhost-user I2C device type.
- **Important symbols/config:** `VHostUserI2C` extends `VHostUserBase`.
- **Dependencies:** base vhost-user infra.
- **Integration role:** Thin type wrapper for transport binding and properties.
- **Risks/study notes:** Same base lifecycle caveats as other lightweight vhost-user devices.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-rng.h`
- **Purpose:** vhost-user RNG device type.
- **Important symbols/config:** `TYPE_VHOST_USER_RNG`, `VHostUserRNG` over `VHostUserBase`.
- **Dependencies:** base vhost-user infra.
- **Integration role:** Reuses generic vhost-user plumbing.
- **Risks/study notes:** Entropy semantics/rate limiting likely backend-driven; verify configuration propagation in `.c`.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-rtc.h`
- **Purpose:** vhost-user RTC device type (newer addition).
- **Important symbols/config:** `VHostUserRTC` extends `VHostUserBase`.
- **Dependencies:** only `vhost-user-base.h`.
- **Integration role:** Minimal typed device for RTC backend.
- **Risks/study notes:** New copyright years suggest recent feature; migration/compat behavior should be checked in implementation.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-scmi.h`
- **Purpose:** vhost-user SCMI device state.
- **Important symbols/config:** explicit fields (`cmd_vq`, `event_vq`, `connected`, `started_vu`) instead of `VHostUserBase`.
- **Dependencies:** virtio/vhost/vhost-user core headers.
- **Integration role:** Customized two-queue management for SCMI command/event model.
- **Risks/study notes:** Manual connection/start booleans mirror blk/scsi patterns; race handling likely non-trivial.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-scsi.h`
- **Purpose:** vhost-user SCSI device on top of `VHostSCSICommon`.
- **Important symbols/config:** `connected`, `started_vu`, `vhost_user`, `vhost_vqs`.
- **Dependencies:** `vhost-scsi-common.h`, `vhost-user.h`.
- **Integration role:** User-backend variant of vhost-scsi sharing common feature/migration logic.
- **Risks/study notes:** Must coordinate common-device lifecycle with vhost-user transport state machine.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-snd.h`
- **Purpose:** vhost-user sound device type.
- **Important symbols/config:** `VHostUserSound` inherits `VHostUserBase`.
- **Dependencies:** base vhost-user stack.
- **Integration role:** lightweight device shell.
- **Risks/study notes:** Audio latency/queue behavior details are outside this header; inspect specialized implementation.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-spi.h`
- **Purpose:** vhost-user SPI device type.
- **Important symbols/config:** `VHostUserSPI` extends `VHostUserBase`.
- **Dependencies:** vhost-user base.
- **Integration role:** transport binding for SPI backend daemon.
- **Risks/study notes:** recently added class; compatibility and feature negotiation paths worth validating.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user-vsock.h`
- **Purpose:** vhost-user vsock device state, built on common vsock base.
- **Important symbols/config:** `VHostUserVSockConf` (`chardev`), `vhost_user`, `virtio_vsock_config`.
- **Dependencies:** `vhost-vsock-common.h`, `virtio_vsock` UAPI.
- **Integration role:** user-backend transport variant for guest-host socket communication.
- **Risks/study notes:** vsock config and CID semantics must stay aligned with common vsock handling.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-user.h`
- **Purpose:** Shared vhost-user protocol state and helpers.
- **Important symbols/config:** protocol feature enum (MQ, CONFIG, INFLIGHT, DEVICE_STATE, etc.), `VhostUserHostNotifier`, `VhostUserState`, init/cleanup/async-close APIs.
- **Dependencies:** chardev frontend, virtio core, memory region/RCU types.
- **Integration role:** Common substrate used by all vhost-user devices.
- **Risks/study notes:** async close exists for race-safe shutdown; notifier reuse/unmap flow is subtle and concurrency-sensitive.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-vdpa.h`
- **Purpose:** Shared data structures/APIs for vhost-vDPA integration, including shadow virtqueue support.
- **Important symbols/config:** `VhostVDPAShared`, `VhostVDPA`, `SVQTransitionState`, ASID constant, DMA map/unmap APIs, IOMMU tracking structures.
- **Dependencies:** IOVA tree, shadow virtqueue, virtio core, kernel vhost types.
- **Integration role:** Cross-device vDPA infrastructure for memory mapping, notifier handling, migration suspension state.
- **Risks/study notes:** multi-ASID/IOMMU mapping complexity is high; comments indicate deliberate shared IOVA-tree tradeoff.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-vsock-common.h`
- **Purpose:** Parent class for kernel and user vhost-vsock devices.
- **Important symbols/config:** fixed queue size/version constants, common queues (`event/recv/trans`), start/stop/save/load hooks, seqpacket feature mode.
- **Dependencies:** qapi common types, vhost/virtio.
- **Integration role:** consolidates common virtio-vsock behavior and migration hooks.
- **Risks/study notes:** post-load timer indicates delayed reactivation logic; migration correctness depends on those hooks.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost-vsock.h`
- **Purpose:** kernel vhost-vsock specific device wrapper.
- **Important symbols/config:** `VHostVSockConf` (`guest_cid`, `vhostfd`), `VHostVSock` extends common parent.
- **Dependencies:** `vhost-vsock-common.h`.
- **Integration role:** concrete kernel-backed vsock device type.
- **Risks/study notes:** CID uniqueness/validation and fd management live outside this header but are central.

## `sources/virtualization-containers/qemu/include/hw/virtio/vhost.h`
- **Purpose:** Core vhost device abstraction and lifecycle API used by many virtio devices.
- **Important symbols/config:** `vhost_dev`, `vhost_virtqueue`, inflight/log structs, backend selectors (`kernel_ops/user_ops/vdpa_ops`), start/stop/config/migration/device-state transfer APIs, feature filter/ack helpers.
- **Dependencies:** `vhost-backend.h`, `virtio.h`, memory and net vhost headers.
- **Integration role:** central glue between virtio frontend state and backend-specific vhost ops.
- **Risks/study notes:** large state machine (init/notifiers/start/stop/cleanup) and conditional `CONFIG_VHOST` stubs can hide runtime feature gaps.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-access.h`
- **Purpose:** Endianness-safe accessor and byte-swap helpers for virtio config/data.
- **Important symbols/config:** `virtio_st*`, `virtio_ld*`, `virtio_tswap{16,32,64}` families using `virtio_vdev_is_big_endian`.
- **Dependencies:** memory access helpers, `virtio.h`, bus header.
- **Integration role:** shared low-level utility for targets/legacy modes with endian variance.
- **Risks/study notes:** correctness depends on `device_endian` being initialized for legacy devices.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-acpi.h`
- **Purpose:** ACPI DSDT generation entry point for virtio-mmio exposure.
- **Important symbols/config:** `virtio_acpi_dsdt_add(scope, base, size, irq, start_index, num)`.
- **Dependencies:** AML and hwaddr types.
- **Integration role:** board/firmware integration path, not device dataplane.
- **Risks/study notes:** IRQ/MMIO range correctness is platform-critical.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-balloon.h`
- **Purpose:** virtio-balloon device state, including stats and free-page hint/reporting machinery.
- **Important symbols/config:** multiple queues (`ivq/dvq/svq/free_page_vq/reporting_vq`), hint status enum, stats timer, iothread/BH, mutex/cond for free-page flow, resettable state.
- **Dependencies:** virtio core, resettable, iothread, UAPI balloon header.
- **Integration role:** memory management cooperation between guest and host.
- **Risks/study notes:** cross-thread synchronization (`free_page_lock`, `block_iothread`) is a key correctness risk area.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-blk-common.h`
- **Purpose:** Declares common virtio-blk config sizing parameters.
- **Important symbols/config:** `virtio_blk_cfg_size_params`.
- **Dependencies:** `virtio.h`.
- **Integration role:** shared feature-dependent config sizing for blk variants.
- **Risks/study notes:** verify consistency with UAPI feature-controlled config layout.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-blk.h`
- **Purpose:** main virtio block device model definitions and request structures.
- **Important symbols/config:** `VirtIOBlkConf` (iothread mapping, queue sizing, discard/write-zeroes settings), `VirtIOBlock`, `VirtIOBlockReq`, merge buffer constants/functions.
- **Dependencies:** block backend layers, iothread, qapi virtio types, `iothread_vq_mapping`.
- **Integration role:** core frontend blk implementation and dataplane request tracking.
- **Risks/study notes:** request list locking (`rq_lock`), ioeventfd transition booleans, and per-vq AioContext assignment are high-risk lifecycle areas.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-bus.h`
- **Purpose:** transport-agnostic virtio bus contract between devices and transports (PCI/MMIO/etc.).
- **Important symbols/config:** `VirtioBusClass` callback table (notify/save/load/notifiers/ioeventfd/IOMMU), `VirtioBusState` ioeventfd tracking, helper APIs for plug/unplug and notifier control.
- **Dependencies:** qdev, virtio core, QOM.
- **Integration role:** central abstraction layer enabling one virtio device model across multiple transports.
- **Risks/study notes:** callback completeness/semantics must match each transport; ioeventfd grab/release interaction with vhost can be subtle.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-crypto.h`
- **Purpose:** virtio-crypto device/model and queue/request definitions.
- **Important symbols/config:** `VirtIOCryptoConf` algorithm capability masks, `VirtIOCryptoReq`, per-data-queue structure, `vhost_started` marker.
- **Dependencies:** cryptodev backend, iothread, virtio crypto UAPI.
- **Integration role:** frontend that maps virtqueue requests to host crypto backend operations.
- **Risks/study notes:** algorithm mask negotiation and per-request iov handling require strict validation.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-dmabuf.h`
- **Purpose:** shared-object registry APIs keyed by UUID for dma-buf/vhost device sharing.
- **Important symbols/config:** `SharedObjectType`, `VirtioSharedObject`, add/remove/lookup/type/free APIs.
- **Dependencies:** UUID utilities, vhost struct.
- **Integration role:** cross-device resource sharing mechanism (notably with virtio-gpu/vhost-user).
- **Risks/study notes:** callers retain ownership of descriptors/pointers; table prevents duplicate UUID insertion but lifecycle coordination is external.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-features.h`
- **Purpose:** 128-bit virtio feature-set helpers and macros.
- **Important symbols/config:** array sizing macros, `VIRTIO_DECLARE_FEATURES`, bit operations (`has/add/clear/and/or/andnot/equal/use_ex`), property macro for feature bits.
- **Dependencies:** bitops + libc memory ops.
- **Integration role:** standardizes feature representation across virtio/vhost stacks.
- **Risks/study notes:** migration/compat now depends on consistent use of extended arrays vs legacy `uint64_t` paths.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-gpu-bswap.h`
- **Purpose:** endian conversion helpers for virtio-gpu command structs.
- **Important symbols/config:** header conversion + specific command converters (`transfer_to_host_2d`, blob ops, scanout blob).
- **Dependencies:** bswap helpers and virtio_gpu UAPI structs.
- **Integration role:** ensures correct parsing on big-endian hosts/targets.
- **Risks/study notes:** only active where needed (`HOST_BIG_ENDIAN` guards); partial structure conversion must track protocol changes.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-gpu-pci.h`
- **Purpose:** PCI proxy base for virtio-gpu variants.
- **Important symbols/config:** `VirtIOGPUPCIBase` (`VirtIOPCIProxy` + `VirtIOGPUBase*`), shared property macro for ioeventfd/vectors.
- **Dependencies:** `virtio-pci.h`, `virtio-gpu.h`.
- **Integration role:** common PCI wrapper used by GPU PCI and VGA-adjacent variants.
- **Risks/study notes:** shared property macro must remain aligned with expectations in class init code.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-gpu-pixman.h`
- **Purpose:** maps virtio-gpu pixel formats to pixman format codes.
- **Important symbols/config:** `virtio_gpu_get_pixman_format` switch.
- **Dependencies:** pixman headers and virtio-gpu format constants.
- **Integration role:** software rendering path format translation.
- **Risks/study notes:** unsupported formats return `0`; callers must handle gracefully.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-gpu.h`
- **Purpose:** full virtio-gpu class hierarchy/data structures for 2D, virgl/gl, rutabaga, and vhost-user GPU.
- **Important symbols/config:** base/device class types, resource/scanout/framebuffer structs, feature flag macros, command queue structs, many helper APIs and callbacks.
- **Dependencies:** console/pixman, vhost-user backend, qapi virtio types, virtio UAPI.
- **Integration role:** major graphics subsystem frontend with multiple backend/renderer modes.
- **Risks/study notes:** very complex async state (BHs, fences, reset paths, dmabuf sharing, hostmem mapping); migration blocking and renderer-state transitions are key study areas.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-input.h`
- **Purpose:** virtio-input core plus HID/host/vhost-user variants.
- **Important symbols/config:** device class callbacks (`change_active`, `handle_status`), config list management, event queue buffering, subtype definitions (keyboard/mouse/tablet/etc.).
- **Dependencies:** vhost-user base, UI input subsystem, virtio input UAPI.
- **Integration role:** bridges host input events/devices into virtio transport.
- **Risks/study notes:** buffering/throttling and active-state transitions can drop events if lifecycle ordering is wrong.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-iommu.h`
- **Purpose:** virtio-iommu device and associated per-bus/per-device tracking state.
- **Important symbols/config:** `IOMMUDevice`, `IOMMUPciBus`, `VirtIOIOMMU` fields (queues, domain/endpoints trees, mutex, reserved regions, granule mode).
- **Dependencies:** PCI, host IOMMU device layer, qapi virtio types, virtio_iommu UAPI.
- **Integration role:** guest-visible DMA translation management and endpoint/domain bookkeeping.
- **Risks/study notes:** concurrency + correctness heavy area; tree/hash consistency and reserved-region behavior are likely defect hotspots.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-md-pci.h`
- **Purpose:** abstract PCI wrapper for virtio memory devices with hotplug lifecycle hooks.
- **Important symbols/config:** `VirtIOMDPCIClass` with `unplug_request_check`, helper functions pre_plug/plug/unplug_request/unplug.
- **Dependencies:** `virtio-pci.h`.
- **Integration role:** shared hotplug policy point for virtio-mem/pmem style devices on PCI.
- **Risks/study notes:** machine-level hotplug integration and error propagation via `Error **` are central.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-mem.h`
- **Purpose:** virtio-mem device state for dynamic memory plug/unplug.
- **Important symbols/config:** property name macros, bitmap/memslot machinery, requested vs actual size, block size, `dynamic_memslots`, notifier lists, class hooks for memslot policy and info.
- **Dependencies:** hostmem backend, resettable, qapi misc types, virtio_mem UAPI.
- **Integration role:** fine-grained guest RAM scaling feature with migration-aware options.
- **Risks/study notes:** memory mapping mode (`dynamic_memslots`) and reset/migration timing (`early_migration`) are high-complexity points.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-mmio.h`
- **Purpose:** virtio-mmio transport proxy/bus definitions and migrated state.
- **Important symbols/config:** transport constants (`VIRT_MAGIC`, versions/vendor), per-queue register shadow `VirtIOMMIOQueue`, proxy fields for feature selectors and queue state.
- **Dependencies:** sysbus, `virtio-bus.h`.
- **Integration role:** non-PCI virtio transport for many non-x86/embedded machine models.
- **Risks/study notes:** legacy vs v2 split (`legacy` flag) affects register semantics and migration compatibility.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-net.h`
- **Purpose:** virtio-net device state including multiqueue, control plane, offloads, failover, RSS, and RSC logic.
- **Important symbols/config:** large `VirtIONet` struct, queue/timer constants, RSS config data, RSC stats/chains, offload and vhost flags.
- **Dependencies:** net core, announce, eBPF RSS, virtio net UAPI.
- **Integration role:** primary virtual NIC frontend with rich performance features.
- **Risks/study notes:** many feature interactions (offloads, multiqueue, failover, RSC) plus migration state preservation make this a high-risk module.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-nsm.h`
- **Purpose:** AWS Nitro Secure Module virtio device model definitions.
- **Important symbols/config:** PCR model (`NSM_MAX_PCRS`, SHA384-sized PCR data), version/module metadata, function pointers for `extend_pcr` and `lock_pcr`.
- **Dependencies:** crypto hash API, virtio core.
- **Integration role:** secure-module emulation over a single virtqueue request/response interface.
- **Risks/study notes:** security-sensitive state transitions (PCR lock/extend ordering) should be audited carefully in implementation.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-pci.h`
- **Purpose:** virtio PCI transport definitions, device proxy state, and type registration framework.
- **Important symbols/config:** flags (ioeventfd, ATS, FLR, AER, legacy/modern behavior), `VirtIOPCIProxy`, queue shadow state, helper APIs for registration/notifiers/shm caps.
- **Dependencies:** PCI/MSI, `virtio-bus.h`.
- **Integration role:** dominant virtio transport on PCI platforms, bridging virtio core with PCI config/BAR/capabilities.
- **Risks/study notes:** legacy/transitional/non-transitional mode interactions are compatibility-critical.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-pmem.h`
- **Purpose:** virtio-pmem device definitions and class hooks.
- **Important symbols/config:** request queue, `start` GPA, memory backend pointer, property macros, class methods for info fill and memory region retrieval.
- **Dependencies:** qapi machine types, virtio core.
- **Integration role:** guest-managed persistent memory flush/control frontend.
- **Risks/study notes:** backend memory region lifetime and hotplug/migration interactions need implementation review.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-rng.h`
- **Purpose:** virtio-rng device state with host rate-limiting controls.
- **Important symbols/config:** single queue model, backend config (`max_bytes`, `period_ms`), quota timer and non-migrated rate-limit state.
- **Dependencies:** RNG backend, virtio RNG UAPI.
- **Integration role:** entropy delivery device from host RNG source to guest.
- **Risks/study notes:** explicit non-migration of quota is intentional; test expectations should account for reset behavior post-migration.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-scsi.h`
- **Purpose:** virtio-scsi core device/common structures and dataplane hooks.
- **Important symbols/config:** common/device types, fixed queue count, config struct with iothread mapping, dataplane state flags and per-vq contexts.
- **Dependencies:** SCSI core, iothread, qapi virtio types, virtio_scsi UAPI.
- **Integration role:** main virtio SCSI HBA frontend used with in-qemu or vhost paths.
- **Risks/study notes:** dataplane start/stop fencing and queue context assignment are likely race-prone areas.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio-serial.h`
- **Purpose:** virtio-serial core, port device API, and bus definitions.
- **Important symbols/config:** `VirtIOSerialPortClass` callbacks, per-port flow-control/throttling state, serial device/bus structs and host<->guest I/O APIs.
- **Dependencies:** virtio console UAPI, QOM/virtio core.
- **Integration role:** multiplexer for console/chardev-style guest-host channels.
- **Risks/study notes:** throttling + partially consumed `VirtQueueElement` state handling is delicate for backpressure correctness.

## `sources/virtualization-containers/qemu/include/hw/virtio/virtio.h`
- **Purpose:** foundational virtio core API, base `VirtIODevice`, `VirtioDeviceClass`, queue APIs, config access, feature negotiation, notifier/ioeventfd helpers.
- **Important symbols/config:** `VirtIODevice` state fields (status/features/config/queues/migration/runtime flags), lifecycle APIs (`virtio_init`, `virtio_set_features*`, `virtio_notify*`, queue ops), inline feature and state helpers.
- **Dependencies:** memory/qdev/net/migration/event-notifier/UAPI ring+config headers.
- **Integration role:** central contract every virtio device and transport depends on.
- **Risks/study notes:** this is a high-blast-radius header; subtle semantics (`use_started`, legacy endianness, notifier masking, queue state) strongly affect correctness and migration compatibility across the whole virtio stack.

