# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies/chunk-257097caf84f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies/chunk-257097caf84f-00002-of-00003_research.md` |
| 3 | 524288-748676 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies/chunk-257097caf84f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-257097caf84f-00001-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies` (chunk 1/3)

### Purpose
This chunk is a recorded QMP handshake/schema snapshot used by libvirt tests for **QEMU 10.0.0 on `s390x`**.  
It captures:
- session init (`qmp_capabilities`)
- version/target discovery (`query-version`, `query-target`)
- a large `query-qmp-schema` result that defines commands, events, enums, objects, alternates, and feature flags.

### Important symbols/configuration
- Version/arch anchors:
  - `qemu.major=10`, `minor=0`, `micro=0`
  - `package="v10.0.0"`
  - `arch="s390x"`
- Core schema pattern:
  - entries with `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`
  - commands/events reference numeric type IDs (`arg-type`, `ret-type`) that are later defined as objects/enums.
- Capability shaping flags:
  - frequent `features: ["deprecated"]` and `features: ["unstable"]`
  - some commands marked `allow-oob: true`
- Notable s390x-related presence in this chunk:
  - `query-s390x-cpu-polarization`
  - `CPU_POLARIZATION_CHANGE`
  - `set-cpu-topology` (unstable)

### Dependencies
- Depends on QEMU’s QMP schema for this exact build/arch.
- Consumed by libvirt capability parsing tests (qemucapabilities data fixtures).
- Indirectly tied to libvirt’s feature detection logic across block, migration, device, network, display, memory, and CPU APIs.

### Integration role
This fixture acts as a **golden input** for regression tests: libvirt parses this reply stream to decide what QEMU features are available on `s390x` for 10.0.0.  
If parser behavior changes, this file helps validate compatibility expectations without requiring a live QEMU process.

### Risks
- **Snapshot brittleness**: command lists/types can drift across QEMU versions, causing test breakage.
- **Partial-chunk risk**: this is chunk 1/3 and ends mid-schema; conclusions about full coverage must wait for chunks 2/3.
- **Opaque numeric typing**: heavy use of numeric type names increases maintenance/debug cost.
- **Unstable/deprecated entries**: tests may accidentally rely on interfaces that are not durable.

### Study notes
- Treat this as structured API metadata, not runtime behavior evidence.
- For analysis, group commands by subsystem (block/migration/device/network/etc.) and track feature flags per command.
- Verify in later chunks whether additional arch-specific or security/accel capabilities are defined before finalizing capability mapping assumptions.

### Chunk 2: `chunk-257097caf84f-00002-of-00003`

## Chunk Notes: `chunk-257097caf84f-00002-of-00003`
Source file: [caps_10.0.0_s390x.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_s390x.replies)

- **Purpose**
  - This chunk captures QMP reply fixtures used by libvirt capability tests for QEMU `10.0.0` on `s390x`.
  - It includes a large `query-qmp-schema` type graph (numeric type IDs), plus runtime probing replies (`query-kvm`, `qom-list-types`, `device-list-properties`).

- **Important symbols/configuration**
  - QAPI schema entries define enums/objects/alternates for block jobs, memory backends, TLS/crypto, chardev backends, migration, input/audio, PCI topology, and image formats.
  - Feature annotations appear in schema members, including `deprecated` and `unstable` (notably many `x-*` and compatibility/debug fields).
  - `query-kvm` reports `{ enabled: true, present: true }`.
  - `qom-list-types` shows extensive `s390x` machine/CPU lineage and device classes, including `s390-pv-guest`, ccw virtio families, vfio/iommufd, and many virtio/vhost variants.
  - `device-list-properties` outputs detailed defaults/capabilities for:
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`
    - `virtio-blk-ccw`, `virtio-net-ccw`, `virtio-scsi-ccw`
    - `vfio-pci`, `scsi-hd`, `usb-redir`, `usb-storage`
  - Negative probes are present and likely intentional: `ide-hd`, `PIIX4_PM`, `kvm-pit` return `DeviceNotFound`.

- **Dependencies**
  - Depends on QEMU QMP command behavior and schema shape for version `10.0.0`.
  - Consumed by libvirt’s qemu capability parsing test pipeline (`qemucapabilitiesdata` fixtures).
  - Tied to `s390x`/ccw platform semantics and KVM availability.

- **Integration role**
  - Acts as a golden reply dataset for regression-testing libvirt’s capability detection logic.
  - Drives expected behavior for feature gating, device/property exposure, and architecture-specific enablement/absence handling.

- **Risks**
  - High brittleness to upstream QEMU changes in property defaults, ordering, or type catalog IDs.
  - `x-*` and `unstable` fields may churn and trigger fixture drift.
  - `DeviceNotFound` cases can flip across machine types/build configs; tests must treat them as context-sensitive expectations.
  - This chunk is partial (starts/ends mid-structures), so some type/command context lives in other chunks.

- **Study notes**
  - Cross-check adjacent chunks for the start of the enclosing `query-qmp-schema` response and continuation after `virtio-gpu-pci`.
  - When updating fixtures, validate both positive capability presence and expected negative probes to avoid false regressions.

### Chunk 3: `chunk-257097caf84f-00003-of-00003`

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
