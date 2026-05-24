# Research: sources/virtualization-containers/qemu/hw/scsi/virtio-scsi-dataplane.c

Source group: `group-036321-13dc3d55d096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/scsi/trace-events`
- **Purpose:** Central tracepoint catalog for QEMU SCSI stack: generic SCSI bus/request lifecycle plus controller-specific backends (mptsas, megasas, pvscsi, esp/ncr/lsi, spapr_vscsi, virtio-scsi, scsi-disk, scsi-generic).
- **Important symbols/configuration:** Event naming mirrors source modules (`scsi_req_*`, `virtio_scsi_*`, `pvscsi_*`, etc.); format strings encode key runtime state (LUN/tag/CDB/LBA/status/resid/IRQ/ring pointers).
- **Dependencies:** QEMU trace infrastructure (`docs/devel/tracing.rst`, generated `trace-hw_scsi.h`), and per-module `trace_...()` callsites.
- **Integration role:** Primary observability surface for debugging command flow, DMA/ring behavior, task management, hotplug/reset paths, and transport/controller failures.
- **Risks:** Trace coverage is broad but selective; missing callsites can give false confidence. A few strings/params show typos or inconsistencies (example: `statuc` in one event signature), which can reduce diagnostic clarity.
- **Study notes:** Use this file as an index before reading implementations; map event families to module state machines to speed triage.

## `sources/virtualization-containers/qemu/hw/scsi/trace.h`
- **Purpose:** Local shim include for generated SCSI trace declarations.
- **Important symbols/configuration:** `#include "trace/trace-hw_scsi.h"`.
- **Dependencies:** Generated trace header from build system.
- **Integration role:** Uniform include point used by SCSI source files for `trace_*` calls.
- **Risks:** Build/trace generation mismatch breaks trace symbol visibility.
- **Study notes:** Minimal file; only relevant when diagnosing trace build integration.

## `sources/virtualization-containers/qemu/hw/scsi/vhost-scsi-common.c`
- **Purpose:** Shared lifecycle/config/fw-path logic for vhost-scsi variants (kernel vhost-scsi and vhost-user-scsi).
- **Important symbols/configuration:** `vhost_scsi_common_start/stop`, `vhost_scsi_common_get_features`, `vhost_scsi_common_set_config`, `vhost_scsi_common_get_fw_dev_path`; abstract type `TYPE_VHOST_SCSI_COMMON`.
- **Dependencies:** vhost core (`vhost_dev_*`), virtio bus notifier callbacks, virtio-scsi config structures, FW path provider.
- **Integration role:** Common start/stop sequencing: host notifiers, guest notifiers, inflight state setup, device start, queue unmasking, and cleanup paths.
- **Risks:** Error-path complexity; notifier/inflight setup ordering is sensitive. In `stop`, cleanup error log prints `ret` instead of local `r`, which can misreport failure details.
- **Study notes:** Read this first to understand both vhost backends’ shared contract and rollback behavior.

## `sources/virtualization-containers/qemu/hw/scsi/vhost-scsi.c`
- **Purpose:** Kernel-backed `/dev/vhost-scsi` virtio-scsi device implementation.
- **Important symbols/configuration:** `kernel_feature_bits`; endpoint management (`vhost_scsi_set_endpoint/clear_endpoint` with WWPN); lifecycle (`realize`, `set_status`, `unrealize`); migration blocker via `migratable` property; optional worker model (`worker_per_virtqueue`).
- **Dependencies:** Linux vhost ioctls/ABI, virtio-scsi common layer, migration blocker APIs, monitor fd parsing.
- **Integration role:** Bridges virtio guest frontend to kernel target backend; performs ABI check, vhost init/start, endpoint binding, and feature/property exposure.
- **Risks:** Hard exits on some runtime failures (`exit(1)` in start/config mismatch paths). Migration is blocked by default unless explicitly allowed; misconfiguration can surprise operators.
- **Study notes:** Focus on realize/start/stop/unrealize state transitions and worker ioctl fallback (`-ENOTTY` handling).

## `sources/virtualization-containers/qemu/hw/scsi/vhost-user-scsi.c`
- **Purpose:** Userspace-backend vhost-user-scsi device over chardev transport.
- **Important symbols/configuration:** `user_feature_bits`; connection/event handlers (`vhost_user_scsi_event`, connect/disconnect); lazy-start via kicks (`start_on_kick`); inflight tracking allocation/free.
- **Dependencies:** vhost-user backend plumbing, chardev frontend APIs, shared vhost-scsi-common, virtio core start/status logic.
- **Integration role:** Manages backend connection lifecycle, retries at realize, restore/start on reconnect, and event-handler reinstallation after disconnect.
- **Risks:** Connection-driven behavior (`connected`, `started_vu`) adds race/error surfaces; disconnection on start failure is aggressive but intentional.
- **Study notes:** Compare with kernel vhost-scsi to isolate transport-specific behavior (connection management + async close).

## `sources/virtualization-containers/qemu/hw/scsi/viosrp.h`
- **Purpose:** Protocol header for IBM VIOS SRP/CRQ/MAD structures used by pSeries/iSeries virtual SCSI paths.
- **Important symbols/configuration:** SRP/MAD unions (`srp_iu`, `mad_iu`, `viosrp_iu`), CRQ format/status enums, capability and reservation enums, architected structs (`viosrp_crq`, `mad_common`, `capabilities`).
- **Dependencies:** `hw/scsi/srp.h` base SRP definitions.
- **Integration role:** ABI contract between partitions/OSes; defines wire layout for command, management, and capability exchanges.
- **Risks:** Wire-format compatibility is strict; field/order/size changes are breaking by design.
- **Study notes:** Treat as protocol spec; review alongside users (e.g., spapr vSCSI code) rather than modifying directly.

## `sources/virtualization-containers/qemu/hw/scsi/virtio-scsi-dataplane.c`
- **Purpose:** IOThread/dataplane setup and ioeventfd notifier lifecycle for virtio-scsi queues.
- **Important symbols/configuration:** `virtio_scsi_dataplane_setup/cleanup/start/stop`; queue-to-AioContext mapping (`iothread` vs `iothread-vq-mapping`), notifier attach/detach, fencing flags (`dataplane_fenced`).
- **Dependencies:** virtio bus notifier hooks, ioeventfd support, memory region transaction batching, block drain APIs, iothread mapping helpers.
- **Integration role:** Enables high-performance multi-queue processing outside main loop and coordinates safe suspend/resume around drain/reset.
- **Risks:** Start/stop failure paths are nuanced; once fenced, behavior changes until stop resets fence. Notifier ordering and transaction boundaries are correctness-critical.
- **Study notes:** Follow notifier lifecycle carefully; this file is central for performance and deadlock-avoidance behavior.

## `sources/virtualization-containers/qemu/hw/scsi/virtio-scsi.c`
- **Purpose:** Core virtio-scsi HBA implementation: queue parsing, SCSI request bridging, TMF handling, events/hotplug, migration hooks, and dataplane interaction.
- **Important symbols/configuration:** `VirtIOSCSIReq`; request parse/complete pipeline; TMF async cancellation across AioContexts (`virtio_scsi_do_tmf_*`, `remaining` atomic); config getters/setters (`sense_size`, `cdb_size`); hotplug/event emission; bus callbacks in `virtio_scsi_scsi_info`.
- **Dependencies:** Virtio core, SCSI core, DMA/IOV helpers, iothread mappings, dataplane module, migration queue element serialization.
- **Integration role:** Main glue between guest virtqueues and QEMU SCSI bus/device model; supports multi-queue, async I/O, task management, and feature-driven guest notifications.
- **Risks:** Concurrency complexity (locks, BH deferral, atomics, multiple AioContexts). Some fatal behavior on malformed migration/request states (`exit(1)`/assert paths) can terminate process.
- **Study notes:** Study in layers: request parsing, command path, TMF path, event/hotplug path, then reset/drain/dataplane interplay.

## `sources/virtualization-containers/qemu/hw/scsi/vmw_pvscsi.c`
- **Purpose:** VMware PVSCSI PCI HBA emulation with request/completion/message rings and MSI/INTx interrupt handling.
- **Important symbols/configuration:** `PVSCSIState`, `PVSCSIRequest`, ring manager (`pvscsi_ring_*`), command handlers table (`pvscsi_commands[]`), MMIO regs (`pvscsi_io_read/write`), SCSI callbacks, VMState sections.
- **Dependencies:** PCI/MSI infra, SCSI bus/request APIs, physical memory DMA helpers, QEMU BH/main loop, `vmw_pvscsi.h` protocol/layout definitions.
- **Integration role:** Emulates guest-visible adapter protocol: ring setup, descriptor consumption, SG conversion, SCSI dispatch, completion posting, and hotplug messages.
- **Risks:** Ring index arithmetic and memory barrier correctness are critical. Some commands intentionally unimplemented; guest behavior depends on fallback. Queue depth/SG limits can drop/abort requests.
- **Study notes:** Track one I/O end-to-end: guest kick -> descriptor pop -> `scsi_req_new/enqueue` -> completion queue -> ring flush -> interrupt.

## `sources/virtualization-containers/qemu/hw/scsi/vmw_pvscsi.h`
- **Purpose:** Public/spec-style definitions for VMware PVSCSI registers, commands, descriptors, flags, and ring sizing.
- **Important symbols/configuration:** `PVSCSIRegOffset`, `PVSCSICommands`, descriptor structs (`PVSCSIRingReqDesc`, `PVSCSIRingCmpDesc`, msg descriptors), SG element format, interrupt bits, ring/page constants.
- **Dependencies:** Used directly by `vmw_pvscsi.c` and implicitly by guest driver compatibility expectations.
- **Integration role:** Canonical device ABI/layout contract for emulation and migration field interpretation.
- **Risks:** Packed struct and constant mismatches break guest interoperability; comments note known constraints (e.g., context semantics, ring power-of-two assumptions).
- **Study notes:** Use as ground truth for binary interface when validating mmio/ring behavior in `vmw_pvscsi.c`.

