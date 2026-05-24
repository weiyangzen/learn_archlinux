### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies` (chunk `257097caf84f-00003-of-00003`)

**Purpose**
- Captured QMP reply fixture data for libvirt capability detection tests on `s390x` with QEMU `10.0.0`.
- This chunk is a late/partial segment focused on device property introspection, machine/cpu capability enumeration, and CLI option schema.

**Important symbols/configuration observed**
- Repeated `device-list-properties` replies for `virtio-*` devices:
  - `virtio-gpu-{pci,ccw,device}`, `virtio-balloon-{pci,ccw,device}`, `virtio-mem-{pci,ccw}`, `virtio-iommu-pci`, `virtio-blk-ccw`, `vhost-user-fs-device`, `usb-host`.
- Common virtio feature toggles appear across devices:
  - `event_idx`, `indirect_desc`, `queue_reset`, `packed`, `in_order`, `any_layout`, `notify_on_empty`, `use-disabled-flag`, `use-started`, `iommu_platform`.
- s390x/ccw-specific identifiers:
  - `dev_id`, `devno`, `subch_id`, `max_revision`.
- Memory backend schema via `qom-list-properties`:
  - `memory-backend-file` and `memory-backend-memfd` properties like `size`, `share`, `prealloc`, `host-nodes`, NUMA policy, hugepage knobs.
- Machine enumeration (`query-machines`):
  - `s390-ccw-virtio-10.0` marked default (`alias: s390-ccw-virtio`), `cpu-max: 248`, `acpi: false`, many older machine types deprecated.
- CPU model data:
  - Large `query-cpu-definitions` and model expansions for `host`/`max`.
  - Deprecated props explicitly surfaced: `bpb`, `te`, `cte`, `csske`.
- Command-line capability map:
  - Extensive `query-command-line-options` entries (`machine`, `drive`, `chardev`, `vnc`, `virtfs`, `fsdev`, etc.).

**Dependencies**
- Depends on QEMU QMP command/reply formats and type names (`child<...>`, `link<...>`, enum-like types).
- Consumed by libvirt test code that parses/stabilizes capabilities against expected fixtures.

**Integration role in test suite**
- Acts as a golden snapshot to validate libvirt’s qemu capability probing/parsing logic for s390x.
- Ensures device features, machine defaults/deprecations, and CPU model expansion behavior are interpreted consistently.

**Risks / fragility**
- Highly version-sensitive: property defaults and available devices can change across QEMU releases.
- Negative cases are encoded and must be preserved (`DeviceNotFound` for `ICH9-LPC`, missing dump tuples for `scsi-block`/`scsi-generic`).
- Same query class appears in multiple probe phases with different outputs (e.g., machine default CPU type differences), so parser/tests must respect probe context/order, not just command name.

**Study notes**
- Treat this as transcript data, not normative docs: semantics come from QEMU, fixture captures one environment.
- For debugging failed capability tests, prioritize:
  1. command ID/order alignment,
  2. device/property name drift,
  3. default-value changes,
  4. s390x-specific model/feature availability deltas.
