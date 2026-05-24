## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_riscv64.replies` (chunk `40b87dea8c11-00002-of-00003`)

**Purpose**
- This chunk is a captured QMP reply fixture used by libvirt capability tests for QEMU 9.1.0 on `riscv64`.
- It records runtime-discovered capabilities, not hand-authored config: schema/types, object model (`qom-list-types`), and per-device property surfaces (`device-list-properties`).

**Important symbols / configuration surfaced here**
- Large `query-qmp-schema` type graph (numeric type IDs like `457`, `505`, `677`, etc.) including:
  - object enums (`memory-backend-*`, `tls-creds-*`, `rng-*`, `authz-*`, migration/block/audio/input enums),
  - unstable/deprecated flags (`features: ["unstable"]`, `["deprecated"]`),
  - union/tagged-object structures used by QMP command validation.
- `query-kvm` result: `enabled=false`, `present=false` (no KVM path in this fixture environment).
- `qom-list-types`: extensive RISC-V-oriented and generic device inventory (virtio/vhost/vfio/tls/authz/filter/memory-backend classes).
- `device-list-properties` highlights for key devices:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-*`, `virtio-balloon-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `usb-redir`, `usb-storage`.
  - Common modern virtio toggles appear (`disable-legacy`, `disable-modern`, `packed`, `event_idx`, `indirect_desc`, `iommu_platform`, queue sizing, iothread links/mapping).
- Expected `DeviceNotFound` probes for non-RISC-V/other-bus devices (`virtio-net-ccw`, `virtio-scsi-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`).

**Dependencies**
- Depends on QEMU’s live QMP introspection output and exact device model set compiled into the tested binary.
- Consumed by libvirt test parsers in `qemucapabilitiesdata` to assert capability detection behavior.

**Integration role in libvirt tests**
- Acts as regression baseline for architecture/version-specific capability parsing.
- Negative probe results (`DeviceNotFound`) are part of expected detection logic, ensuring libvirt gracefully handles absent device classes.
- Property defaults/types drive libvirt feature gating for domain XML translation and CLI generation.

**Risks / fragility**
- High churn risk: `x-*` experimental fields and deprecated fields can change between QEMU versions/build options.
- Fixture sensitivity to ordering and breadth of large QMP lists can make updates noisy.
- Architecture skew risk: assumptions from this RISC-V fixture must not leak into x86/s390 code paths.
- Missing chunk context means some referenced type IDs/aliases may be defined outside this segment.

**Study notes**
- Treat numeric schema IDs as internal graph nodes; map them only through local references in the same fixture set.
- Prioritize parsing logic around:
  - virtio feature toggles and queue/iothread knobs,
  - VFIO migration/display/tracking knobs,
  - memory backend/tls/authz object availability.
- For future diffs, focus on semantic changes (new/removed properties, default flips, missing objects) over raw list length/order noise.
