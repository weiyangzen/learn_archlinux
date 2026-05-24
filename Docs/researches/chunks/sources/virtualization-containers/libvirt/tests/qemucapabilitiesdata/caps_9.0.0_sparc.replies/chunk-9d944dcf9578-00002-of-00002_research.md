## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies` (chunk `00002-of-00002`)

**Purpose**
- Captured QMP transcript fixture for libvirt capability parsing tests against a QEMU 9.0.0 SPARC target.
- This chunk is the tail of the dataset: end of `query-qmp-schema` plus concrete probe replies (`query-kvm`, `qom-list-types`, `device-list-properties`, `qom-list-properties`, `query-machines`, `query-command-line-options`).

**Important symbols / configuration**
- Request/response correlation via `"id": "libvirt-N"` (`libvirt-4`..`libvirt-23` in this chunk).
- Large schema block uses numeric type IDs (`449`..`781`) describing QAPI enums/objects/alternates; includes `deprecated` and `unstable` feature markers.
- Capability-defining probes:
  - `query-kvm` => `{enabled:false,present:false}` (TCG-only behavior expected).
  - `qom-list-types` => available QOM classes (SPARC CPUs/machines, memory backends, chardevs, rng/authz/tls objects, etc.).
  - `query-machines` => SPARC machine set (`SS-5` default, `SS-10`, `SS-20`, `LX`, `SPARCbook`, `leon3_generic`, `none`), `acpi:false`, `numa-mem-supported:false`.
- Negative probes are explicit and meaningful:
  - `DeviceNotFound` for `virtio-blk-pci`, `ide-hd`, `virtio-balloon-*`, `usb-host`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`.
- Positive device/property probes:
  - `scsi-hd` property surface is present and detailed.
  - `memory-backend-file` and `memory-backend-memfd` expose NUMA/prealloc/policy and backend-specific knobs (`mem-path`, `pmem`, `hugetlb`, `seal`, etc.).
- `query-command-line-options` captures broad CLI option schema (`machine`, `chardev`, `drive`, `vnc`, `spice`, `fsdev`, etc.) used by libvirt feature inference.

**Dependencies**
- Depends on QEMU QMP/QAPI output shape for the SPARC binary build.
- Consumed by libvirt test logic that parses capabilities from canned replies.
- Implicit dependency on how this fixture was collected (command order and expected error replies are part of test semantics).

**Integration role**
- Acts as a golden input for libvirt’s qemu capability detection/regression tests on non-x86 architecture.
- Verifies that libvirt correctly handles:
  - absent KVM,
  - architecture-specific machine/device availability,
  - expected probe failures,
  - memory backend/QOM/property discovery.

**Risks**
- Highly version-sensitive: any upstream QEMU schema/property/class changes can break tests even when behavior is still acceptable.
- Numeric QAPI type IDs are opaque and fragile for manual diffing.
- Expected `DeviceNotFound` replies are intentional but brittle if SPARC device set expands.
- Chunk is partial view; full context of earlier commands/results is not present here.

**Study notes**
- Read as paired transactions by `id`; do not interpret entries in isolation.
- Treat error replies as capability signals, not test failures.
- For cross-arch analysis, compare this SPARC fixture against x86/arm fixtures focusing on:
  - machine list,
  - missing virtio/PCI expectations,
  - memory backend property differences,
  - KVM presence flags.
