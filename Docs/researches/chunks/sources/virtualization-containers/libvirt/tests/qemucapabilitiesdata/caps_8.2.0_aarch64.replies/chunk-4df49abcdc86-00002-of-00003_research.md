### CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_aarch64.replies` (bytes 262144–524288)

**Purpose**
- This chunk is a mid-file slice of a libvirt QEMU capability fixture (`.replies`) for QEMU 8.2 on `aarch64`.
- It records raw QMP command/response transcripts used by libvirt tests to validate capability detection and feature gating.

**Important symbols/configuration observed**
- Large `query-qmp-schema` payload section with many numbered schema types (`458`–`774`), including:
  - `meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature flags like `deprecated` and `unstable` on fields/options.
  - High-impact enums: architecture list (`493`), NUMA policy (`495`), chardev backend types (`605`), block format/encryption families (`691`/`702`/`706`/`717`/`720`), audio backend/options (`522`+), virtqueue/virtio-related config.
- `query-kvm` returns `enabled: true`, `present: true`.
- `qom-list-types` returns a very large object model inventory (machines, devices, backends), including `virt-8.2-machine`.
- `device-list-properties` responses present detailed property matrices for:
  - `virtio-blk-pci`
  - `virtio-net-pci`
  - `virtio-scsi-pci`
- `device-list-properties` for `virtio-net-ccw` and `virtio-scsi-ccw` returns `DeviceNotFound` (expected for this target profile).

**Dependencies / integration role**
- Depends on QEMU QMP introspection commands (`query-qmp-schema`, `qom-list-types`, `device-list-properties`, `query-kvm`).
- Consumed by libvirt test code that parses these replies to set capability bits and validate per-arch device/property availability.

**Risks**
- Numbered schema type IDs are dense and hard to diff manually; brittle for human review.
- Capability expectations can shift with QEMU build options (compiled devices/backends change `qom-list-types` and property availability).
- `deprecated`/`unstable` fields may cause false assumptions if tests treat them as stable.
- This is a partial chunk; some referenced types/contexts are outside this slice.

**Study notes**
- Treat this file as canonical snapshot data, not normative API docs.
- For analysis, focus on semantic signals: enum values, property names/defaults, and error classes.
- Cross-chunk stitching should map numbered type IDs to full schema coverage before deriving conclusions.
