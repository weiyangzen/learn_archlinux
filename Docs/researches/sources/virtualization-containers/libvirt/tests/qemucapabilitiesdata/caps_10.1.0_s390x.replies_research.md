# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies/chunk-1cfdf94446db-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies/chunk-1cfdf94446db-00002-of-00003_research.md` |
| 3 | 524288-763794 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies/chunk-1cfdf94446db-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1cfdf94446db-00001-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies` (Chunk `00001/00003`)

### Purpose
This chunk is a captured QMP conversation fixture for libvirt capability probing against **QEMU 10.1.0** on **s390x**.  
It records:
- handshake (`qmp_capabilities`)
- version/target checks (`query-version`, `query-target`)
- a very large `query-qmp-schema` response used to derive feature support.

### Important symbols / configuration
- Early fixed identity signals:
  - `package: "v10.1.0"`
  - `qemu.major/minor/micro = 10.1.0`
  - `arch: "s390x"`
- QMP schema structure uses:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `builtin`, etc.
  - numeric type indirection (`"arg-type": "60"`, `"ret-type": "182"`) resolved later in the same schema.
- Feature flags embedded per command/type:
  - `unstable`
  - `deprecated`
  - command-specific feature markers like `json-cli`, `allow-oob`.
- Strongly visible domains in this chunk:
  - block stack (`blockdev-*`, `block-job-*`, snapshots, exports)
  - migration (`migrate-*`, capabilities/parameters)
  - device/QOM/object APIs (`device_add`, `object-add`, `qom-*`)
  - networking/chardev/display/input
  - security/encryption hooks (SEV/SGX APIs present in schema list)
  - s390x-relevant items (`query-s390x-cpu-polarization`, `dump-skeys`, s390x target variant in CPU info).

### Dependencies
- Depends on QEMU’s QMP schema shape and naming for version 10.1.0.
- Consumed by libvirt test logic that parses reply fixtures to compute/validate capabilities.
- Implicit dependency on stable ordering/content of schema dump for golden-file comparisons.

### Integration role
This file acts as a **golden input** for libvirt’s qemu capability detection tests.  
It validates that libvirt interprets command/event/type availability correctly for the specific `(qemu=10.1.0, arch=s390x)` matrix entry.

### Risks
- High brittleness to upstream QMP churn (new/removed/renamed commands, changed feature tags).
- `unstable` and `deprecated` entries can produce false expectations if test logic treats them like stable capabilities.
- Numeric type IDs are opaque and hard to review manually; mismatch bugs can hide in indirection.
- This chunk is partial (1/3) and ends mid-schema, so conclusions about full capability coverage must wait for remaining chunks.

### Study notes
- Read this fixture as a schema graph, not just a flat command list.
- Track s390x-specific commands/types separately from cross-arch APIs.
- When auditing regressions, diff by:
  1. command/event presence,
  2. feature flags (`unstable`/`deprecated`),
  3. enum values and object members for key APIs (block/migrate/cpu).

### Chunk 2: `chunk-1cfdf94446db-00002-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies` (chunk `00002/00003`)

- **Purpose (from this chunk):** Captured QMP reply fixture for libvirt capability probing against QEMU `10.1.0` on `s390x`, used by tests to validate capability parsing and feature gating.
- **Chunk scope:** Mid-file segment covering:
  - Large `query-qmp-schema`-style type graph (many numbered types/enums/objects/alternates).
  - `query-kvm` result (`enabled: true`, `present: true`).
  - `qom-list-types` result with extensive device/object inventory.
  - `device-list-properties` for key device models (`virtio-blk/net/scsi` on both `pci` and `ccw`, then start of `vfio-pci`).

### Important symbols/configuration

- **Schema/type system capture:** numbered type IDs (`429`..`810` etc.), builtin/meta-types (`enum`, `object`, `array`, `alternate`, `builtin`) representing QMP contract at this QEMU build.
- **Feature metadata:** many fields marked `deprecated` or `unstable` (especially `x-*` knobs), indicating non-stable ABI surface that libvirt should treat carefully.
- **Migration/block/memory coverage:** enums and objects for migration states/capabilities, block formats/encryption (qcow2/vmdk/luks/rbd), memory backends, NUMA/topology, crypto, audio/chardev/input subtrees.
- **s390x-specific surface:** rich `s390x-cpu` model lineage, `s390-ccw-virtio-*` machine types, `virtio-*-ccw`, `vfio-ccw`, `s390-pv-guest`, sclp/flic/tod objects.
- **Device property defaults:** concrete defaults for virtio PCI/CCW devices (queue sizes, offloads, error policies, packed/in_order/event_idx, iommu flags, etc.) that libvirt can map to domain XML behavior.

### Dependencies and integration role

- **Dependencies implied:** QEMU QMP introspection commands (`query-qmp-schema`, `query-kvm`, `qom-list-types`, `device-list-properties`) and libvirt’s qemu capability parser/test harness.
- **Integration role in repo/tests:** golden input for regression tests ensuring libvirt:
  - Detects architecture/machine/device availability correctly.
  - Maps per-device property support/defaults correctly.
  - Handles deprecated/unstable feature flags without breaking compatibility logic.

### Risks in this chunk

- **Version fragility:** Snapshot is tightly coupled to QEMU `10.1.0`; schema/order/values can drift in newer versions.
- **Numeric type indirection:** Numbered type names reduce readability and make manual diffing/error triage harder.
- **Deprecated/unstable fields:** `x-*` and deprecated members can disappear or change semantics, causing brittle parsing if assumed stable.
- **Arch bias:** s390x/ccw-heavy data may not generalize to x86_64/pseries capability expectations.

### Study notes

- Track command IDs for analysis flow:
  - `libvirt-4`: schema dump
  - `libvirt-5`: KVM presence
  - `libvirt-6`: QOM types inventory
  - `libvirt-7..12`: per-device property matrices for virtio PCI/CCW families
- For follow-up chunks, verify:
  - Completion of `vfio-pci` property list (`libvirt-13` starts here).
  - Whether later sections include additional probes/events that libvirt parser also consumes.
- When comparing across versions, focus on:
  - enum/value set changes,
  - default-value changes on hot paths (virtio queues/offloads/iommu),
  - added/removed QOM types and machine aliases.

### Chunk 3: `chunk-1cfdf94446db-00003-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_s390x.replies` (chunk 3/3)

**Purpose**
- QMP fixture data for libvirt capability probing tests on QEMU `10.1.0` / `s390x`.
- This chunk captures late-stage probe replies: device property inventories, machine/cpu enumerations, CPU model expansions, and CLI option schemas.

**Important symbols/configuration observed**
- Core probe commands: `device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-cpu-model-expansion`, `query-command-line-options`, `qmp_capabilities`.
- Device families covered: `virtio-*` (`gpu`, `balloon`, `mem`, `iommu`, `blk`), both `-pci` and `-ccw`; USB (`usb-redir`, `usb-storage`, `usb-host`); `scsi-hd`; `vhost-user-fs-device`.
- S390x-specific fields are explicit on CCW devices: `devno`, `subch_id`, `dev_id`, `max_revision`, `loadparm`.
- Virtio feature toggles recur across devices: `event_idx`, `indirect_desc`, `queue_reset`, `packed`, `in_order`, `disable-legacy`, `disable-modern`, `iommu_platform`.
- Memory backends (`memory-backend-file`, `memory-backend-memfd`) expose `prealloc`, NUMA policy (`host-nodes`, `policy`), sharing/merge flags, and memfd-specific `hugetlb`, `seal`.
- Machine inventory centers on `s390-ccw-virtio-*`; default machine is `s390-ccw-virtio-10.1`, `cpu-max=248`, `acpi=false`, `numa-mem-supported=false`.

**Dependencies and integration role**
- Depends on QEMU’s QMP schema and device model availability for `qemu-system-s390x`.
- Consumed by libvirt test tooling that parses `.replies` into expected capability flags and compatibility behavior.
- `DeviceNotFound` replies for `ide-hd`, `PIIX4_PM`, `kvm-pit`, `ICH9-LPC` act as negative capability signals (arch/machine gating).
- `child<...>` and `link<...>` types (`virtio-backend`, `memory-backend`, `iothread`, `PCI`) indicate object-graph dependencies libvirt must model correctly.

**Risks / fragility**
- High churn risk: very large `query-cpu-definitions` unavailable-feature matrices and `query-cpu-model-expansion` props are version-sensitive.
- Probe-context drift risk: chunk shows two `query-machines` views with different `default-cpu-type` (`host-s390x-cpu` vs `qemu-s390x-cpu`), so parsers must keep accel/context separation.
- Synthetic/placeholder errors (`"The libvirt device dump was not collected for this version+device tuple"` for `scsi-block`/`scsi-generic`) can be misread as real QEMU behavior if not treated specially.
- Descriptions contain minor typos/inconsistencies (for example `Enale device migration`), so tests should key on structure/fields, not free-text.

**Study notes**
- Treat this as a partial tail view: it starts mid-reply (inside `libvirt-13`) and includes non-monotonic command IDs later (`libvirt-1..5`), so sequence interpretation should rely on command/reply pairing, not numeric ordering alone.
- For capability diffs across releases, prioritize stable axes in this chunk: machine list defaults, CPU `migration-safe`/`deprecated-props`, and recurring virtio property presence.
