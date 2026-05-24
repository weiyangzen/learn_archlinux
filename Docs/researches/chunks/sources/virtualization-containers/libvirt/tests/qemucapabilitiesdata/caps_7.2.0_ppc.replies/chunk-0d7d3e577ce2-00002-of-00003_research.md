## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_ppc.replies` (bytes 262144–524288)

### Purpose
This chunk is a captured QMP reply fixture for libvirt capability probing on **QEMU 7.2.0 (ppc target)**. It records schema/type metadata plus command responses that libvirt later parses in tests.

### Important symbols and configuration in this slice
- Large QAPI type table segment (`"name": "450"` through `"704"`) with:
  - Object members, enums, alternates, tagged unions, arrays.
  - Many block/image/crypto/network/input/chardev-related types.
  - Feature flags like `"deprecated"` and `"unstable"` on specific fields.
- Capability probes and notable outcomes:
  - `query-kvm` → `enabled: false`, `present: false` (no KVM acceleration in this capture).
  - `qom-list-types` → very large ppc-heavy type universe (machines, CPUs, virtio/vhost, buses, devices).
  - `device-list-properties` for key devices (`virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `VGA`, `virtio-gpu-pci`, `virtio-balloon-pci`, `pcie-root-port`, `usb-*`, `vhost-user-fs-device`, `virtio-iommu-pci`, etc.).
  - Expected `DeviceNotFound` for unsupported/absent types (`virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`, `kvm-pit`, `ICH9-LPC`).
  - Special error form for missing collected tuples: `scsi-block`, `scsi-generic` (“libvirt device dump was not collected…”).
  - `qom-list-properties` for `memory-backend-file` and `memory-backend-memfd`, including NUMA/prealloc/hugetlb knobs.
  - `query-machines` lists ppc machine set (`g3beige` default, `mac99`, `ppce500`, etc.).
  - `query-cpu-definitions` lists many ppc CPU aliases/model mappings (response truncated in this chunk).

### Dependencies
- Depends on QEMU’s QMP/QOM introspection surface and exact response schema for 7.2.0 ppc.
- Consumed by libvirt test code that parses:
  - type graph IDs,
  - device property lists,
  - machine/cpu availability,
  - error classes/messages.

### Integration role
- Acts as a golden input for libvirt’s qemu capability detection tests.
- Encodes architecture-specific behavior (ppc device set, missing ccw classes, non-KVM environment).
- Supports regression detection when parser logic or expected capabilities change.

### Risks
- Numeric type IDs are opaque and brittle across QEMU versions; easy to mis-diff semantically.
- Presence of `x-*`, deprecated, and unstable properties can cause churn and fragile expectations.
- Distinct error semantics (`DeviceNotFound` vs “not collected for tuple”) may be mishandled if tests assume one form.
- Very large fixture size raises maintenance cost and increases chance of accidental drift.

### Study notes
- Treat this as a **partial fixture slice**, not full source truth.
- For capability logic, compare common virtio PCI properties across `virtio-blk/net/scsi/gpu/balloon/iommu` to identify shared vs device-specific flags.
- Memory backend probing here is important for hostmem XML/QEMU mapping (`mem-path`, `pmem`, `hugetlb`, NUMA policy, prealloc context).
- Ppc machine defaults (`is-default`, `default-cpu-type`, `cpu-max`, `default-ram-id`) are critical for domain defaulting paths in libvirt.
