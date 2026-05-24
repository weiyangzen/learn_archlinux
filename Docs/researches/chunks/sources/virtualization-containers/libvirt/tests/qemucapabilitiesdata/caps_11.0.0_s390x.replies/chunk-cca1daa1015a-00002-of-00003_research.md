## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies` (bytes 262144–524288)

### Purpose
This chunk is a mid-file segment of a recorded QMP reply fixture for libvirt capability detection tests on `s390x` (QEMU 11.0.0 profile). It captures:
- A large `query-qmp-schema` style type graph (numeric type IDs, enums/objects/alternates).
- Runtime capability probes (`query-accelerators`, `qom-list-types`).
- Per-device property probes (`device-list-properties`) for key virtio devices on PCI and CCW buses.

### Important symbols / configuration surfaced
- QAPI type graph entries (`"name": "432"` … `"817"`) define many capability domains:
  - Migration state/features (`442`, `446`, `580`, etc.).
  - Memory backend/object knobs (`496`–`500`, NUMA/HMAT-related `523`–`529`).
  - Confidential guest objects and modes (`508` SEV, `509` SEV-SNP, `510` TDX, `s390-pv-guest` in QOM list).
  - Block/image/encryption formats (`599`, `612`, `615`, `758`, `761`, `753`–`760`).
  - Char/audio/input backends (`643`, `553`, `713`–`720`, `785`–`811`).
- `query-accelerators` result:
  - `enabled: "kvm"`, `present: ["kvm","qtest","tcg"]`.
- `qom-list-types` result shows broad s390x ecosystem:
  - Many CPU model types (`z*`, `gen*`, `host-s390x-cpu`, `max-s390x-cpu`).
  - s390-specific machine/device objects (`s390-ccw-virtio-*`, `s390-flic-*`, `s390-pv-guest`, `vfio-ccw`).
- `device-list-properties` captures defaults and tunables for:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`.
  - `virtio-blk-ccw`, `virtio-net-ccw` (CCW equivalents with `devno/subch_id/loadparm/max_revision`).

### Dependencies
- Depends on QEMU QMP introspection commands and QAPI schema stability for that exact build/version.
- Consumed by libvirt’s qemu capability parser tests (`qemucapabilitiesdata` fixtures), not runtime production logic directly.

### Integration role in libvirt
- Provides deterministic “ground truth” for how libvirt should infer:
  - Accelerator availability/selection.
  - Object model availability via QOM.
  - Device feature support and defaults (virtio queueing, offloads, IOMMU flags, legacy/modern toggles, iothread mapping).
- Especially important for s390x bus differences (PCI vs CCW virtio capability mapping).

### Risks / caveats
- Numeric QAPI type names (`"432"`, `"699"`, etc.) are opaque and version-fragile; consumers must resolve semantically, not hardcode IDs.
- `x-` prefixed properties/features indicate unstable/internal interfaces; risky if treated as stable capabilities.
- Deprecated fields/features appear in schema (e.g., some deprecated enums/fields); parser must ignore or gate carefully.
- Chunk is partial and ends mid `virtio-net-ccw` property list, so conclusions on full property set are incomplete without adjacent chunks.

### Study notes
- Focus on cross-checking PCI vs CCW virtio property parity (`queue-size`, `num-queues`, `packed`, `event_idx`, `iothread-vq-mapping`, offloads).
- Track how libvirt normalizes `OnOffAuto`, `BlockdevOnError`, and link/child property types from these replies.
- For full coverage, read with chunk `00001` and `00003` to capture opening command context and closing probes/results.
