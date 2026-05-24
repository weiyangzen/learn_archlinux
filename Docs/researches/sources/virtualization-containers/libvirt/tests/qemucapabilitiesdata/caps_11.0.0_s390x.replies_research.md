# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies/chunk-cca1daa1015a-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies/chunk-cca1daa1015a-00002-of-00003_research.md` |
| 3 | 524288-768601 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies/chunk-cca1daa1015a-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cca1daa1015a-00001-of-00003`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies` (chunk `00001/00003`)

### Purpose
This chunk is a recorded QMP session fixture used by libvirt tests to model QEMU `v11.0.0` capabilities on `s390x`.  
It captures:
- QMP handshake (`qmp_capabilities`)
- Version/target probing (`query-version`, `query-target`)
- A large `query-qmp-schema` result used for capability inference

### Important symbols/configuration observed
- Environment identity:
  - `qemu.major/minor/micro = 11.0.0`
  - `package = v11.0.0`
  - `arch = s390x`
- Core schema structure:
  - Commands/events/objects/enums represented via `meta-type`
  - Many argument/return types referenced by numeric string names (`"1"`, `"62"`, etc.)
- Feature annotations that matter to capability logic:
  - `features: ["unstable"]`
  - `features: ["deprecated"]`
  - `allow-oob: true` on some commands (e.g., migration/yank-related)
  - command feature flags like `json-cli`, `json-cli-hotplug`
- s390x-relevant signals present in this chunk:
  - `set-cpu-topology` (unstable)
  - `CPU_POLARIZATION_CHANGE` (unstable)
  - `query-s390x-cpu-polarization` (unstable)
  - `dump-skeys`
  - `SCLP_CPI_INFO_AVAILABLE` (unstable)

### Dependencies
- Depends on QEMU QMP schema shape for 11.0.0/s390x.
- Consumed by libvirt test code that parses QMP schema to compute feature/capability flags.
- Indirectly tied to libvirt’s capability gating logic for block, migration, CPU, device hotplug, networking, etc.

### Integration role
This fixture is effectively a golden input for parser/regression tests:
- Verifies libvirt can parse real-world, high-volume schema output.
- Ensures expected capability detection for this specific QEMU version/arch combination.
- Helps catch behavior drift when QEMU schema or libvirt parsers change.

### Risks
- High brittleness to schema drift:
  - command/type additions/removals
  - feature flag changes (`unstable`/`deprecated`)
  - ordering and naming differences
- Numeric type-name references are hard to review manually and can hide semantic changes.
- This is only chunk `1/3`; conclusions about full capability surface are incomplete until remaining chunks are analyzed.
- Chunk ends mid-definition (around enum/object set near `"431"`), so later symbols may alter interpretation.

### Study notes
- Treat this file as protocol-capture test data, not hand-authored API docs.
- For capability research, focus on:
  - command presence/absence
  - per-command `features`
  - architecture-specific command/event availability
- Cross-check with chunks `00002/00003` and `00003/00003` before finalizing any capability matrix.

### Chunk 2: `chunk-cca1daa1015a-00002-of-00003`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies` (bytes 262144–524288)

### Purpose
This chunk is a mid-file segment of a recorded QMP reply fixture for libvirt capability detection tests on `s390x` (QEMU 11.0.0 profile). It captures:
- A large `query-qmp-schema` style type graph (numeric type IDs, enums/objects/alternates).
- Runtime capability probes (`query-accelerators`, `qom-list-types`).
- Per-device property probes (`device-list-properties`) for key virtio devices on PCI and CCW buses.

### Important symbols / configuration surfaced
- QAPI type graph entries (`"name": "432"` … `"817"`) define many capability domains:
  - Migration state/features (`442`, `446`, `580`, etc.).
  - Memory backend/object knobs (`496`–`500`, NUMA/HMAT-related `523`–`529`).
  - Confidential guest objects and modes (`508` SEV, `509` SEV-SNP, `510` TDX, `s390-pv-guest` in QOM list).
  - Block/image/encryption formats (`599`, `612`, `615`, `758`, `761`, `753`–`760`).
  - Char/audio/input backends (`643`, `553`, `713`–`720`, `785`–`811`).
- `query-accelerators` result:
  - `enabled: "kvm"`, `present: ["kvm","qtest","tcg"]`.
- `qom-list-types` result shows broad s390x ecosystem:
  - Many CPU model types (`z*`, `gen*`, `host-s390x-cpu`, `max-s390x-cpu`).
  - s390-specific machine/device objects (`s390-ccw-virtio-*`, `s390-flic-*`, `s390-pv-guest`, `vfio-ccw`).
- `device-list-properties` captures defaults and tunables for:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`.
  - `virtio-blk-ccw`, `virtio-net-ccw` (CCW equivalents with `devno/subch_id/loadparm/max_revision`).

### Dependencies
- Depends on QEMU QMP introspection commands and QAPI schema stability for that exact build/version.
- Consumed by libvirt’s qemu capability parser tests (`qemucapabilitiesdata` fixtures), not runtime production logic directly.

### Integration role in libvirt
- Provides deterministic “ground truth” for how libvirt should infer:
  - Accelerator availability/selection.
  - Object model availability via QOM.
  - Device feature support and defaults (virtio queueing, offloads, IOMMU flags, legacy/modern toggles, iothread mapping).
- Especially important for s390x bus differences (PCI vs CCW virtio capability mapping).

### Risks / caveats
- Numeric QAPI type names (`"432"`, `"699"`, etc.) are opaque and version-fragile; consumers must resolve semantically, not hardcode IDs.
- `x-` prefixed properties/features indicate unstable/internal interfaces; risky if treated as stable capabilities.
- Deprecated fields/features appear in schema (e.g., some deprecated enums/fields); parser must ignore or gate carefully.
- Chunk is partial and ends mid `virtio-net-ccw` property list, so conclusions on full property set are incomplete without adjacent chunks.

### Study notes
- Focus on cross-checking PCI vs CCW virtio property parity (`queue-size`, `num-queues`, `packed`, `event_idx`, `iothread-vq-mapping`, offloads).
- Track how libvirt normalizes `OnOffAuto`, `BlockdevOnError`, and link/child property types from these replies.
- For full coverage, read with chunk `00001` and `00003` to capture opening command context and closing probes/results.

### Chunk 3: `chunk-cca1daa1015a-00003-of-00003`

## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_s390x.replies` (chunk `00003/00003`)

### Purpose
This chunk is a golden QMP/QOM transcript used by libvirt capability-detection tests for **s390x + QEMU 11.0**. It captures what device properties, machine types, CPU models/features, and CLI options QEMU reports, so libvirt can derive stable capability flags and architecture-specific behavior.

### Important symbols and configuration
- `device-list-properties` responses for many devices, notably:
  - s390x **CCW virtio** devices: `virtio-scsi-ccw`, `virtio-balloon-ccw`, `virtio-gpu-ccw`, `virtio-mem-ccw`, `virtio-blk-ccw`.
  - PCI variants: `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `vfio-pci`.
  - Storage/USB: `scsi-hd`, `scsi-block`, `scsi-generic`, `usb-storage`, `usb-host`, `usb-redir`.
- Architecture-negative probes are explicit:
  - `DeviceNotFound` for `ide-hd`, `PIIX4_PM`, `kvm-pit`, `ICH9-LPC` (expected on s390x).
- High-impact property families:
  - Virtio queue/memory features (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `queue_reset`, `use-started`).
  - VFIO migration/debug knobs (`enable-migration`, `migration-events`, many `x-*` debug/override properties).
  - Balloon controls (`free-page-reporting`, `free-page-hint`, `deflate-on-oom`, guest stats polling).
  - Virtio-mem controls (`memdev`, `requested-size`, `dynamic-memslots`, `x-early-migration`).
- QOM backend capabilities:
  - `memory-backend-file` and `memory-backend-memfd` properties (NUMA policy, prealloc, share/reserve, hugeTLB/memfd-specific fields).
- Machine inventory (`query-machines`):
  - Default machine: `s390-ccw-virtio-11.0` (`alias: s390-ccw-virtio`), `cpu-max: 248`, `acpi: false`, `numa-mem-supported: false`.
- CPU model inventory/expansion:
  - Large `query-cpu-definitions` + `query-cpu-model-expansion` (`host`, `max`, static/full), including deprecated props (`bpb`, `te`, `cte`, sometimes `csske`) and long unavailable-feature sets.
- `query-command-line-options` snapshot includes option schemas for `machine`, `drive`, `chardev`, `fsdev`, `virtfs`, etc.

### Dependencies and integration role
- Depends on QEMU QMP/QOM schema output format and exact property names/defaults.
- Consumed by libvirt test code that parses these replies to compute:
  - supported devices/buses on s390x,
  - migration-safe CPU/machine compatibility,
  - feature gating for XML->QEMU translation.
- Cross-links device capabilities with machine/cpu model data, which is critical for policy decisions in libvirt’s qemu driver tests.

### Risks
- **Version drift fragility**: defaults and `x-*` debug properties can change frequently between QEMU releases.
- **Architecture assumptions**: missing devices are expected here; reusing this data on non-s390x would mislead tests.
- **Transcript complexity**: repeated command blocks and large CPU feature lists increase parser brittleness and maintenance cost.
- **Host-sensitive fields**: CPU expansion and unavailable-feature lists can vary with host/kernel/QEMU build config.

### Study notes
- Treat this as a **reference fixture**, not normative API docs.
- For parser debugging, focus first on:
  - `DeviceNotFound` handling,
  - virtio common property normalization across `-pci` vs `-ccw`,
  - machine default/alias resolution,
  - CPU expansion path differences (`static` vs `full`, `host` vs `max`).
- Since this is chunk 3/3 and starts mid-object, confirm conclusions against earlier chunks before changing tests.
