# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_hotplug.c

Source group: `group-029631-5ac8638b3b54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_hotplug.c`

### Purpose
Implements libvirt’s QEMU live device lifecycle: attach, detach, and limited update paths for many device classes (disk, net, hostdev, memory, chr, rng, fs, vsock, watchdog, controllers, etc.), plus vCPU hotplug/unplug and unplug-event coordination.

### Important symbols and configuration
- `CHANGE_MEDIA_TIMEOUT` (5000 ms): wait for tray-eject state.
- `QEMU_UNPLUG_TIMEOUT` / `QEMU_UNPLUG_TIMEOUT_PPC64`: unplug wait budget; PPC64 gets longer timeout.
- `qemuDomainDeleteDevice()`: required wrapper around monitor `device_del` for XML-backed devices; handles `-2` (missing in QEMU) and event-race fallback.
- Unplug state helpers:
  - `qemuDomainMarkDeviceAliasForRemoval()`
  - `qemuDomainWaitForDeviceRemoval()`
  - `qemuDomainSignalDeviceRemoval()`
  - `qemuDomainResetDeviceRemoval()`
- Entry points:
  - `qemuDomainAttachDeviceLive()`
  - `qemuDomainDetachDeviceLive()`
  - `qemuDomainUpdateDeviceLive()`
- vCPU control:
  - `qemuDomainSetVcpusInternal()`
  - `qemuDomainSetVcpuInternal()`
  - selection/filtering helpers for hotpluggable entities.

### Dependency map (from code usage)
- QEMU monitor command layer: `qemuMonitorAddDeviceProps`, `qemuMonitorDelDevice`, `qemuMonitorAddObject`, `qemuMonitorDelObject`, netdev/chardev/file-handle ops.
- Domain model and validation: `virDomainDef*`, per-device defs/finders/compatibility checks.
- Storage/block stack: blockdev chain attach/detach, throttling filters, managed PR daemon/object.
- Host integration: cgroup setup/teardown, security labeling, namespace setup/teardown, network plumbing (bridge/ovs/macvtap/tap), passt/slirp/vhostuser, virtiofs launcher.
- Event/audit: `virDomainAudit*`, device added/removed events, vCPU events.
- Capability gating: `virQEMUCapsGet(...)` checks for optional QEMU features.

### Integration role
- Acts as the central orchestration layer between:
  - domain XML/runtime definition updates,
  - monitor/QMP transactions,
  - host-side resource preparation/cleanup,
  - async event synchronization.
- Enforces per-device hotplug support matrix and performs rollback on partial failures.
- Ensures runtime state and persisted/live domain structures stay coherent after operations.

### High-risk areas
- Race handling around unplug events (`DEVICE_DELETED`) vs monitor command failures/timeouts.
- Multi-step attach/detach transactions with partial success (backend created, device add fails, guest exits mid-operation).
- Complex network update rules in `qemuDomainChangeNet()`; many mutable/immutable fields and special cases.
- Hostdev paths with IOMMUFD/VFIO FD passing and memlock/cgroup/security sequencing.
- Disk media change path (tray open/remove/insert/throttling) and rollback correctness.
- vCPU granularity logic (entities may represent multiple logical CPUs); partial selection is rejected but remains subtle.
- “Best-effort” cleanup helpers (fdset/object/chardev removals) can hide residual resource leaks when failures stack.

### Study notes
- Read this file as patterns:
  - `Prep/validate -> host setup -> monitor action -> def mutation -> audit/event -> rollback`.
- For detach flows, track two phases:
  - monitor removal request,
  - libvirt model cleanup after event/timeout logic.
- For updates, only a few device classes are supported live:
  - disk, net, graphics password/settings subset, memory (`virtio-mem` requested size).
- Useful anchors for deeper review:
  - `qemuDomainAttachNetDevice()` and `qemuDomainChangeNet()`
  - `qemuDomainAttachHostPCIDevice()` / `qemuDomainRemoveHostDevice()`
  - `qemuDomainAttachMemory()` / `qemuDomainRemoveMemoryDevice()`
  - `qemuDomainSetVcpusInternal()` / `qemuDomainSetVcpuInternal()`

