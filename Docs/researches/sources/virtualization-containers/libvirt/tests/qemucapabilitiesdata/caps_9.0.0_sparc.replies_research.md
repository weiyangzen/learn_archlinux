# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies/chunk-9d944dcf9578-00001-of-00002_research.md` |
| 2 | 262144-483198 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies/chunk-9d944dcf9578-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9d944dcf9578-00001-of-00002`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.replies` (chunk 1/2)

**Purpose**
- Captured QMP request/response transcript used as test fixture data for libvirt capability detection.
- Establishes baseline capabilities for `qemu-system-sparc` at version `9.0.0` (`package: qemu-9.0.0-1.fc40`).

**Important symbols / configuration observed**
- Handshake flow: `qmp_capabilities` → `query-version` → `query-target` → `query-qmp-schema`.
- Architecture marker: `"arch": "sparc"`.
- Schema entries use `meta-type` (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`) plus numeric type indirection (`"arg-type": "58"`, `"ret-type": "[180]"`, etc.).
- Feature markers are explicit and test-relevant:
- `"features": ["deprecated"]` on legacy interfaces (`drive-backup`, `nbd-server-add/remove`, etc.).
- `"features": ["unstable"]` on `x-*` commands/types.
- `allow-oob: true` appears on selected commands (`migrate-recover`, `migrate-pause`, `yank`, `query-yank`).
- Broad command surface present in this chunk: block layer, jobs, NBD/export, chardev/netdev, display/VNC/SPICE, migration, QOM/device hotplug, memory/NUMA, tracing/stats, virtio debug, CXL injection.

**Dependencies**
- Depends on QEMU QMP schema output format and command naming for QEMU 9.0.0.
- Depends on libvirt test harness/parser that consumes `.replies` fixtures under `tests/qemucapabilitiesdata/`.
- Distro build identity (`fc40`) is embedded, which may matter if tests compare literal payloads.

**Integration role**
- Acts as a golden input for libvirt’s qemu capability probing logic.
- Lets tests verify parsing of:
- Version/arch identity.
- Command/event availability.
- Deprecated/unstable/oob feature flags.
- Complex schema typing via indirect numeric type references.

**Risks / gotchas**
- This is only chunk 1/2; schema is truncated mid-type (`name: "448"`), so full type graph is not visible here.
- Numeric type IDs are opaque and brittle for manual reasoning; consumers must resolve references correctly.
- Presence of unstable/deprecated entries can cause false assumptions if not filtered by policy.
- Arch-specific capability differences (sparc vs x86/aarch64) can break generic expectations.

**Study notes**
- Read this file as a schema snapshot, not runtime behavior.
- For capability diffs, focus on command/event names and `features` fields rather than numeric type IDs.
- Correlate with chunk 2/2 to complete missing tail types/enums before drawing conclusions about full support matrix.

### Chunk 2: `chunk-9d944dcf9578-00002-of-00002`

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
