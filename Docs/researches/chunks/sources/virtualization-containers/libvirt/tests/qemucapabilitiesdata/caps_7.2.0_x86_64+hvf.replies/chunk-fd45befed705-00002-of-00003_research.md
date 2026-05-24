## Chunk Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64+hvf.replies` (chunk 2/3)

### Purpose
This chunk is a recorded QMP reply fixture used by libvirt capability tests for `qemu 7.2.0` on `x86_64` with `hvf`. It captures:
- QAPI type metadata (many object/enum/alternate definitions),
- runtime capability probes (`query-kvm`, `qom-list-types`),
- per-device property inventories (`device-list-properties`),
- selected QOM class property dumps (`qom-list-properties`).

### Important Symbols / Configuration
- Numeric QAPI type IDs (`445`..`704`) define structured schemas for memory backends, block/image formats, chardev backends, input enums, PCI topology, etc.
- Feature markers appear in schema:
- `deprecated` fields (e.g., several `opened`/`loaded` flags),
- `unstable` throttling fields (`x-iops-*`, `x-bps-*`).
- `query-kvm` result:
- `enabled: false`, `present: false` (critical for HVF profile behavior).
- `qom-list-types` contains extensive device/type universe (machine types, CPU models, virtio/vhost/vfio, PCI bridges, IOMMU, memory backends, etc.).
- `device-list-properties` coverage includes:
- virtio (`blk/net/scsi/gpu/balloon/mem/iommu`),
- storage (`scsi-hd`, `ide-hd`, `usb-storage`),
- platform devices (`PIIX4_PM`, `ICH9-LPC`, `mch`, `pcie-root-port`),
- passthrough (`vfio-pci`),
- USB (`usb-redir`, `usb-host`),
- IOMMU (`intel-iommu`, `amd-iommu`).
- Negative probes:
- `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` => `DeviceNotFound`,
- `scsi-block` / `scsi-generic` => explicit “device dump was not collected” error string.

### Dependencies
- Depends on QEMU QMP command surface and QAPI schema as serialized in this run.
- Consumed by libvirt test code that parses capability replies and device property sets.
- Tied to accelerator/arch tuple (`x86_64+hvf`), not a generic KVM/Linux profile.

### Integration Role
This fixture is effectively a contract for libvirt’s capability-detection logic:
- determines which devices/properties should be considered available,
- validates handling of absent/unsupported devices and special error forms,
- validates memory backend and CPU feature introspection paths.

### Risks / Fragility
- Numeric schema IDs are order-sensitive; upstream QAPI regeneration can shift IDs and break strict fixture comparisons.
- `x-*` properties are implementation/internal knobs and may drift between QEMU builds.
- Mixed negative outcomes (`DeviceNotFound` vs “not collected”) require parser/tests to distinguish semantic absence from fixture incompleteness.
- HVF run reporting no KVM may expose code paths that incorrectly assume KVM-based features.

### Study Notes
- Cross-map these numeric types with chunk 1/3 and 3/3 to recover full semantic names and command contexts.
- Pay special attention to:
- memory backend structs (`memory-backend-file`, `memory-backend-memfd`) and NUMA policy fields,
- virtio feature toggles (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `disable-legacy`),
- accelerator-dependent differences (`query-kvm` false while many KVM-related types still listed in QOM).
