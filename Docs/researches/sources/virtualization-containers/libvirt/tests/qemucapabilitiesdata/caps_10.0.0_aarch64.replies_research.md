# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies/chunk-cf4cd2fd735a-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies/chunk-cf4cd2fd735a-00002-of-00003_research.md` |
| 3 | 524288-719148 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies/chunk-cf4cd2fd735a-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cf4cd2fd735a-00001-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies` (chunk 1/3)

**Purpose**
- Golden test fixture capturing a QMP session transcript for `qemu 10.0.0` on `aarch64`.
- Used by libvirt tests to validate capability detection/parsing against a fixed, reproducible QMP schema.

**Important symbols / configuration in this chunk**
- Handshake flow appears at top: `qmp_capabilities` → `query-version` (`10.0.0`, package `v10.0.0`) → `query-target` (`arch: aarch64`) → `query-qmp-schema`.
- Main payload is `query-qmp-schema` output listing:
- `command` entries (`name`, `arg-type`, `ret-type`, optional `allow-oob`, `features`).
- `event` entries (`name`, `arg-type`).
- Type system entries (`meta-type`: `object`, `enum`, `array`, `alternate`, `builtin`) keyed by numeric/string type IDs (`"58"`, `"[58]"`, etc.).
- Capability-relevant families visible in this chunk:
- Block layer (`blockdev-*`, `query-block*`, `block-job-*`, dirty bitmaps, snapshot/backup/mirror, exports/NBD).
- Migration (`migrate*`, `query-migrate*`, migration capabilities/parameters, dirty-rate controls).
- Device/QOM (`device_add/del`, `object-add/del`, `qom-*`, `query-machines`, `query-cpus-fast`).
- Network/chardev/display/input/TPM/VNC and various `x-` unstable debug/introspection commands.
- Explicit feature markers include `deprecated` and `unstable`, which are important for libvirt gating logic.

**Dependencies**
- Depends on QEMU’s QMP schema shape for version `10.0.0` and target `aarch64`.
- Consumed by libvirt test code that parses `.replies` fixtures in `qemucapabilitiesdata`.
- Indirectly tied to libvirt capability-mapping rules (command presence + feature tags → capability flags).

**Integration role**
- Acts as a baseline input for regression tests ensuring libvirt’s QEMU capability detection stays stable across parser or mapping changes.
- Provides breadth across subsystems so one fixture exercises many capability probes in one run.

**Risks / caveats**
- Numeric type IDs are schema-local and brittle to QEMU schema churn; parser logic must not assume stability across versions.
- `deprecated`/`unstable` features can cause false assumptions if tests treat mere presence as production-safe capability.
- Architecture-specific behavior matters: this fixture is `aarch64`; using it as a generic QEMU 10 model can hide cross-arch differences.
- This is only chunk `1/3`; type/enum definitions are incomplete here (chunk ends mid `461` enum), so full interpretation requires later chunks.

**Study notes**
- When reviewing later chunks, track completion of truncated type graphs (`461+`) and any additional commands/events not yet seen.
- Pay attention to migration/block feature flags and `allow-oob` commands (`migrate-recover`, `migrate-pause`, `yank`) since they often drive nuanced libvirt capability bits.
- Cross-check against sibling fixtures (other versions/arches) to isolate what is truly new in `10.0.0` vs inherited behavior.

### Chunk 2: `chunk-cf4cd2fd735a-00002-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies` (chunk `cf4cd2fd735a-00002-of-00003`)

**Purpose**
- This chunk is a captured QMP reply fixture for libvirt capability probing against QEMU 10.0.0 on aarch64.
- It records machine-readable capability surfaces (schema/types, available QOM classes, and device property maps) that libvirt tests consume for deterministic parsing/feature detection.

**Important symbols and configuration in this chunk**
- Large **QAPI type table** segment (`name` IDs ~462–802) with:
  - `meta-type: object/enum/array/alternate`
  - tagged unions via `tag` + `variants` (for example block/image encryption and format-specific structures).
- High-signal enums/objects:
  - Architecture enum (`507`) includes `aarch64`, `x86_64`, `riscv64`, etc.
  - NUMA and memory policies (`510`, `512`, `515`, `516`).
  - Memory backend objects (`484`–`488`) with `mem-path`, `hugetlb`, `seal`, `prealloc-*`.
  - Security objects for SEV/SNP (`496`, `497`) and TLS credentials (`500`–`503`).
  - Block/image format families (`583`, `717`–`752`, `783`–`793`) including qcow2/vmdk/luks/rbd/file.
  - Chardev/network backend structures (`628`, `753`–`761`, `646`–`648`).
- `query-kvm` result shows `{ "enabled": true, "present": true }`.
- `qom-list-types` returns a very large class inventory (machines, buses, virtio/vhost/vfio devices, backends, object types).
- `device-list-properties` for `virtio-blk-pci` includes many migration/perf/compat toggles (for example `disable-legacy`, `disable-modern`, `num-queues`, `queue-size`, `write-cache`, `iommu_platform`, `discard`, `write-zeroes`, `iothread-vq-mapping`).
- Start of `device-list-properties` for `virtio-net-pci` is present but truncated in this chunk.

**Dependencies**
- Depends on QEMU’s runtime QMP introspection outputs and naming stability for this exact build/target.
- Depends on libvirt test parsers understanding:
  - numeric type indirection,
  - optional/default fields,
  - deprecated/unstable feature markers (`features: ["deprecated"]`, `["unstable"]`).

**Integration role**
- Acts as ground-truth input for `qemucapabilities` tests, letting libvirt map raw QMP capabilities into its internal feature flags and domain XML behavior for aarch64.
- Cross-checks that libvirt recognizes available object types (for example memory backends, TLS, vhost-user classes) and per-device property knobs.

**Risks**
- Version fragility: ordering/content of QOM type lists and property sets can drift between QEMU point releases.
- Parser robustness risk from mixed metadata:
  - deprecated fields still present,
  - unstable `x-*` fields,
  - deeply nested tagged unions.
- Partial-chunk risk: unresolved references to types defined outside this segment and incomplete `virtio-net-pci` property list can hide edge cases.

**Study notes**
- When reviewing downstream parsing logic, focus on:
  - handling of optional/defaulted fields vs required fields,
  - treatment of deprecated/unstable flags,
  - mapping of `virtio-blk-pci` queue/cache/error-policy knobs into libvirt capability bits.
- Validate final interpretation using chunk 1/3 and 3/3, especially for type IDs referenced here but not defined in this slice and for the full `virtio-net-pci` property output.

### Chunk 3: `chunk-cf4cd2fd735a-00003-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_aarch64.replies` (chunk `00003/00003`)

### Purpose
This chunk is a captured QMP reply fixture for libvirt capability probing on **QEMU 10.0.0 aarch64**. It encodes what devices/properties exist (or fail to exist) so libvirt tests can validate capability detection and feature gating.

### Important symbols/configuration surfaced
- Repeated `device-list-properties` responses for major device classes:
  - Virtio PCI devices (`virtio-net-pci`, `virtio-scsi-pci`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`)
  - Passthrough/storage/display (`vfio-pci`, `scsi-hd`, `ide-hd`, `usb-storage`, `VGA`, `nvdimm`, `pcie-root-port`, `vhost-user-fs-device`)
- Arch/platform absence captured as explicit errors:
  - `virtio-*-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`, `usb-host` => `DeviceNotFound`
  - `scsi-block`/`scsi-generic` marked as “dump not collected for this version+device tuple”
- QOM property probes:
  - `memory-backend-file`, `memory-backend-memfd` (NUMA policy, prealloc, hugepage knobs)
  - `max-arm-cpu` (SVE widths, `pauth`, `pmu`, `aarch64`, KVM timing flags)
  - `virt-10.0-machine` and `none-machine` (machine-level ACPI/IOMMU/highmem/DTB/NVDIMM controls)
- Platform inventories:
  - `query-machines` includes `virt-10.0` (alias `virt`) and many board models with deprecation flags.
  - `query-cpu-definitions` and `query-cpu-model-expansion` for `host` and `max`.
  - `query-gic-capabilities` shows GICv3 (kernel+emulated) and emulated GICv2.
- Behavior edge:
  - `query-cpu-model-expansion` with `hv-passthrough` returns `GenericError` (“unexpected parameter”), useful as a negative capability expectation.

### Dependencies
- Depends on QEMU QMP/QOM schema and exact property names/defaults.
- Consumed by libvirt qemu capability test machinery (`qemucapabilitiesdata` fixtures).
- Implicitly tied to architecture (`aarch64`) and QEMU version (`10.0.0`), including experimental `x-*` properties.

### Integration role
This data is a golden snapshot used to ensure libvirt:
- Maps supported devices/features correctly for aarch64.
- Rejects/omits unsupported device families.
- Handles migration-, IOMMU-, virtio-, and machine-level knobs consistently across upgrades.

### Risks
- High brittleness: default values and `x-*` debug/compat properties can change between QEMU versions.
- False regressions if probe collection is incomplete (`not collected` tuples).
- Arch confusion risk: ccw/legacy PC device absence is expected on this target and must not be treated as failures.
- Duplicate/reshuffled probe sequences in the fixture can complicate parser assumptions if order-sensitive.

### Study notes
- Treat this as **partial-file context**: chunk starts/ends mid-stream, so global sequencing should be confirmed against earlier chunks.
- For regression analysis, prioritize:
  - device presence/absence transitions,
  - default flips on virtio flags (`event_idx`, `packed`, `iommu_platform`, etc.),
  - machine-level flags (`acpi`, `iommu`, `highmem*`, `gic-version`),
  - CPU feature exposure (`sve*`, `pauth`, `pmu`).
