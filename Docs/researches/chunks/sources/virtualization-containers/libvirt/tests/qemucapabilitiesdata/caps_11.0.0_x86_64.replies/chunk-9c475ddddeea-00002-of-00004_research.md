## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (chunk `00002/00004`)

**Purpose**
- Captures a large QMP capability/introspection snapshot used by libvirt tests to emulate/verify behavior against QEMU 11.0.0 on `x86_64`.
- This chunk is mostly schema metadata (`meta-type` enums/objects/alternates with numeric type IDs) plus concrete probe replies (`query-accelerators`, `qom-list-types`, and `device-list-properties`).

**Important symbols / configuration observed**
- Extensive QAPI schema fragments: migration states/features, memory backends, TLS/auth objects, block format/encryption models, char device backends, audio backend options, input event encodings, NUMA/HMAT/topology objects, and crypto enums.
- Frequent feature markers:
- `features: ["unstable"]` for experimental fields (`x-*` style and selected migration knobs).
- `features: ["deprecated"]` for legacy compatibility fields.
- Accelerator probe reply shows `enabled: "kvm"` with present accelerators `kvm`, `mshv`, `qtest`, `tcg`.
- `qom-list-types` includes machine types (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `nitro-machine`), many CPU model variants (Intel/AMD generations), and broad device classes (virtio/vhost/vfio/xen/cxl/tpm/audio/etc.).
- `device-list-properties` for `virtio-blk-pci` shows many transport/feature toggles and defaults (`disable-legacy=auto`, queue/vector sizing, discard/write-zeroes, iothread mappings, error policies, PCIe `x-*` knobs).

**Dependencies**
- Depends on QEMU QMP/QAPI stability for the tested version; numeric type IDs and enum memberships reflect exact upstream schema at capture time.
- Consumed by libvirt test code that parses replay files and derives capability support from command/reply sequences.
- Implicit dependency on host build options, since `qom-list-types`/device property availability can vary by configured QEMU features.

**Integration role in libvirt tests**
- Acts as a golden input for qemu capability detection logic without launching real VMs during unit/regression tests.
- Validates libvirt handling of:
- Accelerator detection.
- Device/property probing for virtio and PCI features.
- Feature gating for unstable/deprecated QMP members.
- Ensures compatibility logic tracks high-cardinality CPU model catalogs and object type trees.

**Risks / maintenance concerns**
- Very high churn surface: upstream QEMU adds/removes enum values, properties, and types frequently; stale snapshots can cause false regressions.
- Numeric type names (`"472"`, `"599"`, etc.) are opaque and brittle for human review; semantic meaning requires cross-referencing surrounding schema entries.
- Presence of unstable/deprecated fields increases parsing fragility if code assumes permanence.
- Chunk is truncated (`virtio-net-pci` property list cut at `ctrl_vla...`), so conclusions here are partial.

**Study notes**
- Map this chunk to libvirt capability parser paths for:
- QAPI introspection handling.
- `query-accelerators` parsing.
- `qom-list-types` and `device-list-properties` normalization.
- Compare with adjacent chunks to reconstruct full command sequence boundaries and ensure no missed command/reply pairs.
- Pay special attention to how libvirt treats `x-*` properties and `features: ["unstable"]`/`["deprecated"]` markers in generated capabilities.
