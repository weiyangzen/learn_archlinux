## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies` (chunk `00002/00004`)

### Purpose
This chunk is a recorded QMP reply fixture used by libvirt capability parsing tests for QEMU `8.1.0` on `x86_64`. It captures introspection outputs (schema/type metadata and device/property capabilities) so tests run deterministically without a live QEMU process.

### Important symbols / configuration seen
- Large QAPI-like type catalog with numeric type IDs (`441`..`752` in this slice), including:
  - `meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`.
  - capability-relevant enums: memory policy (`default|preferred|bind|interleave`), backend modes, encryption formats, block/image format options, audio/chardev/socket types, etc.
- Object/feature markers:
  - `features: ["unstable"]` on `x-*` items.
  - `features: ["deprecated"]` on some fields (`opened`, `loaded`, legacy commands).
- Executed probes and replies:
  - `query-kvm` -> `{enabled: true, present: true}`.
  - `qom-list-types` -> extensive type graph (machine types, CPU models, virtio/vhost/vfio devices, memory backends, TLS/authz/secret objects).
  - `device-list-properties` for key devices (`virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `PIIX4_PM`, `usb-redir`, `usb-storage`, `kvm-pit`, `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-gpu-device`).
  - Missing on this arch: `virtio-net-ccw`, `virtio-scsi-ccw` -> `DeviceNotFound`.

### Dependencies
- Depends on QEMU QMP command surface and QAPI schema shape for 8.1.0.
- Consumed by libvirt test code that parses:
  - object model (`qom-list-types`),
  - per-device tunables (`device-list-properties`),
  - accelerator state (`query-kvm`).

### Integration role
- Acts as a golden snapshot for regression tests in libvirt’s qemu capability detection.
- Encodes x86_64-specific availability and defaults (for machine types, virtio/vfio/display/storage properties), which libvirt maps into internal feature flags and XML behavior.

### Risks
- High churn risk from `x-*` and `unstable` properties; snapshots can stale quickly across QEMU minor releases.
- Numeric type IDs are opaque and order-sensitive; parser assumptions tied to numbering/order can be brittle.
- Deprecated fields still present; parser must tolerate both old/new forms.
- Arch-specific negatives (`*-ccw` not found) must not be generalized to non-x86 targets.

### Study notes
- Capability modeling in this fixture is largely “presence + defaults” driven.
- Virtio devices expose many common transport toggles (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `disable-modern/legacy`), useful for comparing libvirt feature gating logic.
- Block/storage sections include rich error-policy and geometry knobs, important for mapping XML to safe defaults.
- Display stack coverage (`VGA`, `qxl`, `virtio-gpu*`, `vmware-svga`) is broad in this chunk; good anchor for GPU capability extraction tests.
