## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (chunk 2/4)

### Purpose
This chunk is a captured QMP reply fixture used by libvirt capability tests for QEMU 9.0.0 on `x86_64`.  
It provides deterministic introspection output so parsers can infer supported features/devices without running live QEMU.

### Important symbols/configuration
- Large `query-qmp-schema` type table (numeric type IDs like `443`, `456`, `643`, etc.):
  - Heavy use of `enum`, `object`, `array`, `alternate`, and tagged `variants`.
  - Many capability-bearing enums include `deprecated`/`unstable` feature flags.
  - Covers memory backends, block formats/encryption, chardev transports, audio backends, PCI topology objects, virtio/vhost metadata, and error/event schemas.
- `query-kvm` result: `enabled=true`, `present=true` (KVM is available in this fixture).
- `qom-list-types`:
  - Very broad object/device inventory for x86 machine types (`pc-q35-*`, `pc-i440fx-*`, many CPU models, virtio/vhost/vfio classes, memory backends, CXL/IOMMU objects).
- `device-list-properties` snapshots for:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `PIIX4_PM`, `usb-redir`, `usb-storage` (truncated at chunk end).
- Expected negative probes:
  - `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (consistent with non-s390x target).

### Dependencies and integration role
- Depends on QMP protocol shape and QEMU’s runtime introspection commands (`query-kvm`, `qom-list-types`, `device-list-properties`).
- Consumed by libvirt test logic that parses these replies to build/validate `qemucapabilities` bitmaps and property support matrices.
- Works as a golden dataset: changes here reflect upstream QEMU behavior drift and can trigger parser/test updates.

### Risks
- Snapshot brittleness: minor QEMU changes (new props/defaults/order) can break strict fixture-based expectations.
- Numeric schema type IDs are opaque and hard to review manually; mapping errors are easy.
- `x-` prefixed and `unstable` fields can disappear/rename across versions.
- Deprecated fields are still present; parser must distinguish “present but legacy” from “supported for new configs”.
- Chunk is partial (ends mid `usb-storage` property list), so full context requires adjacent chunks.

### Study notes
- Pattern to track: each probe appears as `execute` + `return`/`error`; useful for parser state-machine tests.
- Capability inference often comes from:
  - existence of QOM types,
  - existence/default/type of device properties,
  - command success vs `DeviceNotFound`.
- Architecture gating is visible via missing `*-ccw` devices even when many virtio PCI variants exist.
