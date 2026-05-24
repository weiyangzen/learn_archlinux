## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies` (chunk `00002/00003`)

- **Purpose**
  - This chunk is a captured QMP transcript fixture for libvirt capability probing against **QEMU 7.2.0 on x86_64**.
  - It records both schema/type metadata and command replies used by libvirt tests to validate capability detection and device-property parsing.

- **Important symbols/configuration in this chunk**
  - Large block of **QAPI type graph entries** (`name: "445"` … `name: "704"`) with `meta-type` values (`object`, `enum`, `array`, `alternate`) and feature flags (`deprecated`, `unstable`).
  - Key enum/object families visible here:
    - Memory backends and NUMA policy (`policy` type `471`, `memory-backend-file`, `memory-backend-memfd` fields like `prealloc`, `hugetlb`, `mem-path`, `seal`).
    - Block/image creation and encryption types (`qcow2`, `vmdk`, `luks`, `rbd`, cipher/hash enums).
    - Chardev/network endpoint structures and enums (`inet/unix/vsock/fd`, many `chardev-*` subtypes).
    - Input/key/button enums and trace/injection-related block I/O enums.
  - Runtime probe replies include:
    - `query-kvm` => `enabled/present: true`.
    - `qom-list-types` => extensive available machine/device/object class inventory.
    - `device-list-properties` for many key devices (`virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `pcie-root-port`, `virtio-mem-pci`, `virtio-iommu-pci`, etc.).
    - Expected negative probes on x86 (`virtio-*-ccw` => `DeviceNotFound`).
    - Missing tuple capture errors for `scsi-block`/`scsi-generic` in this fixture.

- **Dependencies**
  - Consumed by libvirt’s QEMU capability test/parsing stack (qemucapabilities test data path).
  - Semantics depend on QEMU QMP/QAPI behavior and on build-time-enabled device models/features in the probed binary.

- **Integration role**
  - Acts as a deterministic golden input for regression tests: libvirt parses this transcript to derive supported machine types, device properties, feature flags, and architecture-specific absence/presence.
  - Bridges raw QMP surface (`qom-list-types`, `device-list-properties`, `qom-list-properties`) to libvirt’s internal capability model.

- **Risks / fragility**
  - **High churn surface**: `x-*` experimental fields, `deprecated`/`unstable` tags, and long property lists can change across QEMU minors.
  - **Ordering sensitivity**: numeric QAPI type IDs and long enumerations are brittle if test logic assumes stable ordering.
  - **Build/arch variance**: fixture encodes x86 assumptions (e.g., no CCW devices); using it outside matching target/build can cause false failures.
  - **Partial capture boundaries**: this is mid-file; full probe sequencing/context is not visible in this chunk alone.

- **Study notes**
  - Compare shared virtio PCI property patterns (`disable-legacy`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`) across blk/net/scsi/balloon/gpu/iommu.
  - Track memory backend deltas: `memory-backend-file` (`mem-path`, `pmem`, `discard-data`) vs `memory-backend-memfd` (`hugetlb`, `hugetlbsize`, `seal`).
  - For capability logic, treat `DeviceNotFound` and “not collected for this tuple” as distinct outcomes (absence vs fixture coverage gap).
