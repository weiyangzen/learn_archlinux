## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk `2d10db534bff-00002-of-00004`)

### Purpose
This chunk is a **recorded QMP transcript fixture** for libvirt capability tests against **QEMU 8.2.0 (x86_64)**.  
It captures expected introspection outputs so libvirt can parse and validate supported features deterministically in tests.

### Important symbols / configuration seen in this chunk
- Large QAPI schema segment (`meta-type` = `enum|object|array|alternate|builtin`) with numeric type IDs (`438`…`774`), including:
  - Block/job schemas (`blockdev-*`, dirty bitmaps, backup/snapshot variants).
  - Object/backend enums (`authz-*`, `memory-backend-*`, `tls-creds-*`, `rng-*`, `sev-guest`, `thread-context`, etc.).
  - Many `features: ["deprecated"]` and `features: ["unstable"]` markers.
- Capability probes and replies:
  - `query-kvm` → `{ enabled: true, present: true }`.
  - `qom-list-types` → long x86_64-centric type inventory (machines, CPU models, virtio/vhost/vfio, buses, backend objects).
  - `device-list-properties` for key devices:
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`
    - `vfio-pci`
    - `scsi-hd`, `ide-hd`
    - `PIIX4_PM`
    - `usb-redir`, `usb-storage`
    - `kvm-pit`
    - `VGA` (chunk ends while starting `vmware-svga`)
- Negative capability checks:
  - `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected for this target build/arch).

### Dependencies
- Depends on QEMU QMP command surface and QAPI schema shape for 8.2.0.
- Consumed by libvirt test code that parses:
  - Type availability (`qom-list-types`)
  - Property-level feature flags/defaults (`device-list-properties`)
  - KVM presence/enabled state.

### Integration role
This fixture anchors libvirt’s **qemu capability detection logic**:
- Determines which devices/properties are considered available.
- Verifies handling of arch/build-specific absence (`*-ccw` not found on this x86_64 sample).
- Validates parsing of unstable/deprecated schema annotations without runtime QEMU dependency.

### Risks
- **High churn risk**: schema IDs/order and property lists can change between QEMU releases.
- **Brittleness risk**: tests may fail on harmless upstream output reordering or renamed `x-*` experimental properties.
- **Semantics risk**: deprecated/unstable fields present in fixture may be removed later, requiring parser resilience.
- **Partial-chunk caution**: this excerpt is mid-file and ends mid-reply, so conclusions must be scoped to visible commands only.

### Study notes
- Treat this as generated protocol data, not hand-authored logic.
- For analysis, group by probe type:
  1. QAPI schema definitions
  2. global capability probes (`query-kvm`, `qom-list-types`)
  3. per-device property matrices.
- Pay attention to:
  - `default-value` behavior (libvirt feature defaults).
  - `type` hints like `OnOffAuto`, `BlockdevOnError`, `link<iothread>`, `child<...>`.
  - Expected error paths (`DeviceNotFound`) as first-class capability signals.
