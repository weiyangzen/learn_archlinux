### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies` (chunk `cf4cd2fd735a-00002-of-00003`)

**Purpose**
- This chunk is a captured QMP reply fixture for libvirt capability probing against QEMU 10.0.0 on aarch64.
- It records machine-readable capability surfaces (schema/types, available QOM classes, and device property maps) that libvirt tests consume for deterministic parsing/feature detection.

**Important symbols and configuration in this chunk**
- Large **QAPI type table** segment (`name` IDs ~462–802) with:
  - `meta-type: object/enum/array/alternate`
  - tagged unions via `tag` + `variants` (for example block/image encryption and format-specific structures).
- High-signal enums/objects:
  - Architecture enum (`507`) includes `aarch64`, `x86_64`, `riscv64`, etc.
  - NUMA and memory policies (`510`, `512`, `515`, `516`).
  - Memory backend objects (`484`–`488`) with `mem-path`, `hugetlb`, `seal`, `prealloc-*`.
  - Security objects for SEV/SNP (`496`, `497`) and TLS credentials (`500`–`503`).
  - Block/image format families (`583`, `717`–`752`, `783`–`793`) including qcow2/vmdk/luks/rbd/file.
  - Chardev/network backend structures (`628`, `753`–`761`, `646`–`648`).
- `query-kvm` result shows `{ "enabled": true, "present": true }`.
- `qom-list-types` returns a very large class inventory (machines, buses, virtio/vhost/vfio devices, backends, object types).
- `device-list-properties` for `virtio-blk-pci` includes many migration/perf/compat toggles (for example `disable-legacy`, `disable-modern`, `num-queues`, `queue-size`, `write-cache`, `iommu_platform`, `discard`, `write-zeroes`, `iothread-vq-mapping`).
- Start of `device-list-properties` for `virtio-net-pci` is present but truncated in this chunk.

**Dependencies**
- Depends on QEMU’s runtime QMP introspection outputs and naming stability for this exact build/target.
- Depends on libvirt test parsers understanding:
  - numeric type indirection,
  - optional/default fields,
  - deprecated/unstable feature markers (`features: ["deprecated"]`, `["unstable"]`).

**Integration role**
- Acts as ground-truth input for `qemucapabilities` tests, letting libvirt map raw QMP capabilities into its internal feature flags and domain XML behavior for aarch64.
- Cross-checks that libvirt recognizes available object types (for example memory backends, TLS, vhost-user classes) and per-device property knobs.

**Risks**
- Version fragility: ordering/content of QOM type lists and property sets can drift between QEMU point releases.
- Parser robustness risk from mixed metadata:
  - deprecated fields still present,
  - unstable `x-*` fields,
  - deeply nested tagged unions.
- Partial-chunk risk: unresolved references to types defined outside this segment and incomplete `virtio-net-pci` property list can hide edge cases.

**Study notes**
- When reviewing downstream parsing logic, focus on:
  - handling of optional/defaulted fields vs required fields,
  - treatment of deprecated/unstable flags,
  - mapping of `virtio-blk-pci` queue/cache/error-policy knobs into libvirt capability bits.
- Validate final interpretation using chunk 1/3 and 3/3, especially for type IDs referenced here but not defined in this slice and for the full `virtio-net-pci` property output.
