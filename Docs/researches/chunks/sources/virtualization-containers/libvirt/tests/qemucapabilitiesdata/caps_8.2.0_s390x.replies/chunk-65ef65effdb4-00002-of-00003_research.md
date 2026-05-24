### Chunk Notes: [caps_8.2.0_s390x.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies)

- **Purpose (from this chunk)**: Captures QMP capability-discovery replies for QEMU 8.2.0 on `s390x`, used as a golden test fixture for libvirt capability parsing.
- **What this chunk contains**:
  - A large **QMP schema/type map** (numeric type IDs `~455-774`) with `object`, `enum`, `array`, `alternate` definitions.
  - `query-kvm` result: `enabled=true`, `present=true` (KVM acceleration available).
  - `qom-list-types` result: long inventory of available QOM types, strongly `s390x`/`ccw`-oriented (`s390-ccw-virtio-*`, many `*-s390x-cpu` models, `vfio-ccw`, `s390-pv-guest`, etc.).
  - Many `device-list-properties` replies for key devices (`virtio-{blk,net,scsi}-{pci,ccw}`, `vfio-pci`, `scsi-hd`, `usb-storage`, `virtio-gpu-*`, `virtio-balloon-*`, `virtio-iommu-pci`, `vhost-user-fs-device`), including defaults and typed fields.
  - Expected `DeviceNotFound` errors for non-s390 machine assumptions (`ide-hd`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`, `usb-host`).

- **Important symbols/configuration signals**:
  - Common virtio feature knobs across devices: `packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `queue_reset`, `use-started`, `use-disabled-flag`.
  - Transport-specific split is explicit: `*-pci` exposes PCI capability toggles (`disable-legacy`, `x-pcie-*`), while `*-ccw` exposes channel-subsystem IDs (`devno`, `subch_id`, `dev_id`, `max_revision`).
  - Security/memory/storage schema areas are present (LUKS, qcow2/vmdk/rbd, throttling, memory-backend types), indicating broad parser coverage requirements.

- **Dependencies / assumptions**:
  - Depends on QEMU QMP command semantics and output shape (`query-qmp-schema`, `qom-list-types`, `device-list-properties`, `query-kvm`).
  - Depends on an `s390x` QEMU build with KVM and architecture-specific device model set.
  - Libvirt tests depend on stable-enough field names/defaults for capability extraction.

- **Integration role in libvirt**:
  - Acts as a reproducible input for libvirt’s qemu capability probing logic, especially architecture-specific feature gating and device-property support detection.
  - Negative probes (`DeviceNotFound`) are also capability signals, not just failures.

- **Risks / fragility**:
  - Numeric schema IDs are opaque and version-coupled; parser logic must not rely on numeric ordering.
  - Default values and optional fields in `device-list-properties` can drift across QEMU minors, causing fixture churn.
  - Cross-arch assumptions are risky: devices missing on `s390x` are normal and must be handled gracefully.
  - Chunk is truncated (`libvirt-29` tail), so completeness of the final probe sequence cannot be inferred here.

- **Study notes**:
  - Compare `virtio-*` PCI vs CCW property sets to understand libvirt’s bus-specific XML/QEMU argument generation.
  - Treat this as a capability matrix snapshot: available QOM types + per-device properties + explicit missing devices together define what libvirt should expose.
