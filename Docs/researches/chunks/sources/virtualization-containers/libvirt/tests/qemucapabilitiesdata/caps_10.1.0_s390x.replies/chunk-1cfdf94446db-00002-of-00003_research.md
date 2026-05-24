## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies` (chunk `00002/00003`)

- **Purpose (from this chunk):** Captured QMP reply fixture for libvirt capability probing against QEMU `10.1.0` on `s390x`, used by tests to validate capability parsing and feature gating.
- **Chunk scope:** Mid-file segment covering:
  - Large `query-qmp-schema`-style type graph (many numbered types/enums/objects/alternates).
  - `query-kvm` result (`enabled: true`, `present: true`).
  - `qom-list-types` result with extensive device/object inventory.
  - `device-list-properties` for key device models (`virtio-blk/net/scsi` on both `pci` and `ccw`, then start of `vfio-pci`).

### Important symbols/configuration

- **Schema/type system capture:** numbered type IDs (`429`..`810` etc.), builtin/meta-types (`enum`, `object`, `array`, `alternate`, `builtin`) representing QMP contract at this QEMU build.
- **Feature metadata:** many fields marked `deprecated` or `unstable` (especially `x-*` knobs), indicating non-stable ABI surface that libvirt should treat carefully.
- **Migration/block/memory coverage:** enums and objects for migration states/capabilities, block formats/encryption (qcow2/vmdk/luks/rbd), memory backends, NUMA/topology, crypto, audio/chardev/input subtrees.
- **s390x-specific surface:** rich `s390x-cpu` model lineage, `s390-ccw-virtio-*` machine types, `virtio-*-ccw`, `vfio-ccw`, `s390-pv-guest`, sclp/flic/tod objects.
- **Device property defaults:** concrete defaults for virtio PCI/CCW devices (queue sizes, offloads, error policies, packed/in_order/event_idx, iommu flags, etc.) that libvirt can map to domain XML behavior.

### Dependencies and integration role

- **Dependencies implied:** QEMU QMP introspection commands (`query-qmp-schema`, `query-kvm`, `qom-list-types`, `device-list-properties`) and libvirt’s qemu capability parser/test harness.
- **Integration role in repo/tests:** golden input for regression tests ensuring libvirt:
  - Detects architecture/machine/device availability correctly.
  - Maps per-device property support/defaults correctly.
  - Handles deprecated/unstable feature flags without breaking compatibility logic.

### Risks in this chunk

- **Version fragility:** Snapshot is tightly coupled to QEMU `10.1.0`; schema/order/values can drift in newer versions.
- **Numeric type indirection:** Numbered type names reduce readability and make manual diffing/error triage harder.
- **Deprecated/unstable fields:** `x-*` and deprecated members can disappear or change semantics, causing brittle parsing if assumed stable.
- **Arch bias:** s390x/ccw-heavy data may not generalize to x86_64/pseries capability expectations.

### Study notes

- Track command IDs for analysis flow:
  - `libvirt-4`: schema dump
  - `libvirt-5`: KVM presence
  - `libvirt-6`: QOM types inventory
  - `libvirt-7..12`: per-device property matrices for virtio PCI/CCW families
- For follow-up chunks, verify:
  - Completion of `vfio-pci` property list (`libvirt-13` starts here).
  - Whether later sections include additional probes/events that libvirt parser also consumes.
- When comparing across versions, focus on:
  - enum/value set changes,
  - default-value changes on hot paths (virtio queues/offloads/iommu),
  - added/removed QOM types and machine aliases.
