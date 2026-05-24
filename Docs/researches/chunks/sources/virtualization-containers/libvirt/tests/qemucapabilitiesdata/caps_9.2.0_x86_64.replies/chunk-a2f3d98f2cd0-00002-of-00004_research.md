### Chunk Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies` (chunk `a2f3d98f2cd0-00002-of-00004`)

**Purpose**
- Captures recorded QMP replies for libvirt capability-detection tests against QEMU 9.2 on `x86_64`.
- This chunk is mostly schema/type inventory plus capability probes (`query-kvm`, `qom-list-types`, `device-list-properties`).

**Important symbols / configuration surfaced in this chunk**
- Large `query-qmp-schema` type table (numeric type IDs like `458`, `579`, `624`, etc.) defining enums/objects/alternates used by QMP.
- Object/category enums include:
  - QOM/object names (`458`) with `features: ["unstable"]` entries like `x-remote-object`, `x-vfio-user-server`.
  - Architecture enum (`504`) including `x86_64`, `aarch64`, `s390x`, etc.
  - Memory backend policy/types (`507`, `481`–`485`), NUMA/HMAT (`509`–`513`), SEV/SNP (`493`, `494`, `531`, `532`).
  - Block/image/encryption schema (`579`+, `593`+, `604`+, `738`+), including qcow2/vmdk/luks/rbd/file branches.
  - Chardev/socket/audio/input related schema (`618`+, `624`, `641`+, `693`+).
- `query-kvm` returns `enabled: true`, `present: true`.
- `qom-list-types` contains extensive x86-centric machine/device model universe (many `pc-q35-*`, `pc-i440fx-*`, CPU model variants, virtio/vhost/vfio object types).
- `device-list-properties` captured for:
  - `virtio-blk-pci`
  - `virtio-net-pci`
  - `virtio-scsi-pci`
  - `vfio-pci`
  - `scsi-hd` (response is cut mid-entry at chunk boundary)
- `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected for x86_64 binary).

**Dependencies and integration role**
- Depends on QEMU QMP command surface and specific build-time enabled devices/objects.
- Consumed by libvirt test code that parses replies and derives `qemuCapabilities` flags, supported devices/properties, and architecture-specific behavior.
- Works as a golden snapshot: regression signal when parser logic or expected capability mapping changes.

**Risks / fragility**
- High churn risk: many `x-*` and `unstable` fields can change across QEMU minors, causing fixture drift.
- Deprecated fields are present (e.g., deprecated enum members/properties), so parser/tests must tolerate legacy + new forms.
- Device property defaults (queue sizes, feature toggles, migration flags) are version-sensitive and can cause noisy test diffs.
- Chunk is partial; some objects/properties are truncated here, so conclusions should be merged with adjacent chunks before final mapping decisions.

**Study notes**
- Treat this as an x86_64 capability fingerprint: absence of `*-ccw`, presence of broad PCI/virtio/vfio stack, many machine-version aliases.
- For parser work, prioritize:
  - tagged unions (`tag` + `variants`)
  - `features` annotations (`deprecated`, `unstable`)
  - defaulted optional members (`default: null`) vs required fields.
- For migration/security features, cross-check `vfio-pci` migration-related props and SEV/SNP schema blocks in neighboring chunks for full coverage.
