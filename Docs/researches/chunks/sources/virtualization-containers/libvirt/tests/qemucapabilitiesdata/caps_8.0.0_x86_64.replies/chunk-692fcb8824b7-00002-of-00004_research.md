## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.replies` (bytes 262144–524288)

### Purpose
This chunk is captured QMP reply data used by libvirt capability tests for a QEMU 8.0.0 x86_64 environment. It records:
- QAPI schema fragments (`meta-type` objects/enums/alternates with numeric type IDs).
- Runtime probe results (`query-kvm`, `qom-list-types`).
- Per-device property surfaces via `device-list-properties`.

### Important symbols / configuration
- Numeric schema types (`447`…`742`) define many command/property structures and enums; common patterns:
  - `meta-type: object/enum/alternate/array`
  - optional fields via `"default": null`
  - feature tags like `"deprecated"` and `"unstable"`.
- Notable enum/config families in this chunk:
  - Memory backends / NUMA / HMAT (`479`, `480`, `484`, `485`, `486`).
  - Chardev/socket/audio backends (`578`+, `584`, `599`–`652`).
  - Block/image format and encryption options (`539`, `664`–`699`, `724`–`742`).
  - Input/key/button/axis enums (`610`, `715`, `735`, `736`).
- Probe outcomes:
  - `query-kvm` reports `enabled: true`, `present: true`.
  - `qom-list-types` returns a very large x86_64-oriented type graph (machines, CPUs, buses, devices).
  - `device-list-properties` includes `virtio-*`, `vfio-pci`, `VGA`, `qxl`, `intel-iommu`, etc.
  - Expected negatives for this arch: `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw` => `DeviceNotFound`.

### Dependencies
- Depends on QEMU QMP/QAPI behavior and exact output shape for version/arch.
- Consumed by libvirt test code that parses capability replies and derives feature support.
- Implicit dependency on deterministic ordering/content of returned type/property lists in fixtures.

### Integration role
- Acts as a golden fixture backing libvirt’s qemu capability detection regression tests.
- Encodes what libvirt should “see” on x86_64 QEMU 8.0.0:
  - available device models,
  - accepted properties/defaults,
  - unsupported architecture-specific devices (ccw family),
  - feature flags (`x-*`, deprecated/unstable markers).

### Risks
- High drift risk across QEMU versions: property defaults, names, and lists can change and break fixture comparisons.
- `x-*` properties are internal/unstable by convention; relying on them in detection logic is brittle.
- Deprecated fields/features remain present; parsers must not treat them as stable forward contracts.
- Numeric type IDs are hard to reason about in isolation; mapping errors are easy if parser assumptions shift.
- This chunk is partial and ends mid-entry (`"extended-tseg-mbytes"` type string is truncated), so conclusions must be limited to visible content.

### Study notes
- Track capabilities by semantic property names, not positional list order.
- Separate arch-specific expectations (x86_64 vs s390 ccw devices) in tests.
- Pay special attention to:
  - virtio transport/device variants (`-pci`, `-device`, `-non-transitional`, `-transitional`),
  - block/image encryption schema branches (LUKS/qcow variants),
  - deprecated/unstable feature annotations in schema-derived logic.
