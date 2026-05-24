### CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.replies` (chunk 3/4)

**Purpose**
- This chunk is a QMP reply fixture segment used to model QEMU `11.0.0` capabilities on `x86_64` with SGX-related probing enabled.
- It captures command/response pairs (`id: libvirt-8` through partial `libvirt-50`) for device properties, machine types, CPU models, SGX/SEV queries, and command-line option schemas.

**Important symbols / configuration surfaced**
- Repeated `device-list-properties` blocks for many devices: `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `VGA`, `qxl`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `usb-*`, `vhost-user-fs-device`, etc.
- Explicit unsupported-device signals via `DeviceNotFound` for `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`.
- `query-machines` includes versioned `pc-i440fx-*` and `pc-q35-*`; default machine shown as `pc-i440fx-11.0` (`alias: pc`), with `q35` alias also present.
- `qom-list-properties` for `memory-backend-file`/`memory-backend-memfd` and `max-x86_64-cpu` (very large feature/property surface).
- `query-cpu-definitions` lists many CPU models, aliases, `migration-safe`, and `unavailable-features`.
- Security capability probes:
  - `query-sev-capabilities` returns error (`SEV is not enabled in KVM`).
  - `query-sgx-capabilities` returns SGX enabled with two EPC sections (node 0 and 1).
- `query-cpu-model-expansion` (`host`, static) shows a large normalized feature map (partial in this chunk).

**Dependencies and data contracts**
- Depends on stable QMP schema/type names (`OnOffAuto`, `size`, `link<...>`, `child<...>`, enum-like string domains).
- Depends on libvirt test parsers correctly interpreting:
  - per-device property defaults/types,
  - machine deprecation/default flags,
  - CPU model aliasing and unavailable feature lists,
  - capability query errors vs successful returns.

**Integration role**
- Acts as golden input for libvirt capability-detection tests, especially around:
  - device support matrix,
  - machine type enumeration,
  - CPU model compatibility/migration logic,
  - SGX/SEV feature detection behavior.

**Risks / edge cases**
- Many `x-*`/debug properties are unstable across QEMU revisions and can make fixtures brittle.
- Presence of both legacy and modern/alias feature names in CPU properties increases normalization risk.
- SGX capability response and host CPU expansion properties can diverge semantically; parser logic must handle layered capability sources carefully.
- Unsupported-device errors are architecture/machine dependent; overgeneralizing these results would be unsafe.
- Chunk is truncated mid-`libvirt-50`, so final conclusions for that expansion entry require chunk 4.

**Study notes**
- Track recurring virtio feature flags (`packed`, `in_order`, `event_idx`, `iommu_platform`, `queue_reset`) across device classes.
- Compare PCI vs non-PCI variants and explicit `DeviceNotFound` results to infer arch-specific exposure.
- For CPU work, separate:
  - model catalog (`query-cpu-definitions`),
  - property universe (`qom-list-properties max-x86_64-cpu`),
  - resolved host profile (`query-cpu-model-expansion`).
