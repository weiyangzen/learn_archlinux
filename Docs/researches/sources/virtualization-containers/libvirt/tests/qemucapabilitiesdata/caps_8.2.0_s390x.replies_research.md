# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies/chunk-65ef65effdb4-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies/chunk-65ef65effdb4-00002-of-00003_research.md` |
| 3 | 524288-684484 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies/chunk-65ef65effdb4-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-65ef65effdb4-00001-of-00003`

## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies` (bytes 0–262144)

### Purpose
This chunk is a recorded QMP session fixture for libvirt capability probing against **QEMU 8.2.0** on **s390x**.  
It captures:
- QMP handshake (`qmp_capabilities`)
- version/arch discovery (`query-version`, `query-target`)
- a large `query-qmp-schema` reply enumerating supported commands, events, and types.

### Important symbols/configuration
- Session IDs: `libvirt-1..4` tie requests to replies.
- Version pin: `qemu { major: 8, minor: 2, micro: 0 }, package: "v8.2.0"`.
- Target pin: `arch: "s390x"`.
- Schema model:
  - `meta-type`: `command | event | object | enum | array | alternate | builtin`
  - command entries with `arg-type` / `ret-type` numeric type IDs
  - type table entries named by numeric strings (`"0"`, `"1"`, …), plus builtins (`str`, `int`, `bool`, `any`)
  - feature flags like `deprecated`, `unstable`, `allow-oob`.
- s390x-relevant presence in this chunk includes entries like:
  - `query-s390x-cpu-polarization`
  - `CPU_POLARIZATION_CHANGE`
  - `set-cpu-topology` (unstable feature)
  - `dump-skeys`
  - `s390-pv-guest` in QOM type enums.

### Dependencies
- QEMU QMP protocol/schema output format.
- libvirt test machinery that replays/parses `*.replies` fixtures under `qemucapabilitiesdata`.
- Tight coupling to QEMU 8.2.0 command/type inventory.

### Integration role
This fixture is baseline input for libvirt’s capability detection logic: it validates that libvirt correctly infers available QMP features, command support, and architecture-specific capabilities for `s390x` without requiring a live QEMU instance during tests.

### Risks
- High brittleness to QEMU schema churn (new/removed commands, changed feature flags, type graph shifts).
- Numeric type-ID indirection is hard to diff/review manually and easy to misread.
- `unstable`/`deprecated` markers can cause false assumptions if consumers treat presence as stable support.
- This is only **chunk 1/3**; schema is truncated mid-type (`"454"`), so full interpretation requires remaining chunks.

### Study notes
- Build a command→type map first (command name, arg-type, ret-type, features), then resolve only needed type IDs.
- Track architecture-specific deltas (especially s390x CPU/polarization, PV-related QOM entries) separately from generic QMP commands.
- When debugging capability regressions, compare this fixture against neighboring version fixtures (e.g., `8.1.x`, `8.2.x`, `8.3.x`) and focus on:
  - command presence/absence,
  - feature-flag changes,
  - migration/block job schema changes.

### Chunk 2: `chunk-65ef65effdb4-00002-of-00003`

### Chunk Notes: [caps_8.2.0_s390x.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies)

- **Purpose (from this chunk)**: Captures QMP capability-discovery replies for QEMU 8.2.0 on `s390x`, used as a golden test fixture for libvirt capability parsing.
- **What this chunk contains**:
  - A large **QMP schema/type map** (numeric type IDs `~455-774`) with `object`, `enum`, `array`, `alternate` definitions.
  - `query-kvm` result: `enabled=true`, `present=true` (KVM acceleration available).
  - `qom-list-types` result: long inventory of available QOM types, strongly `s390x`/`ccw`-oriented (`s390-ccw-virtio-*`, many `*-s390x-cpu` models, `vfio-ccw`, `s390-pv-guest`, etc.).
  - Many `device-list-properties` replies for key devices (`virtio-{blk,net,scsi}-{pci,ccw}`, `vfio-pci`, `scsi-hd`, `usb-storage`, `virtio-gpu-*`, `virtio-balloon-*`, `virtio-iommu-pci`, `vhost-user-fs-device`), including defaults and typed fields.
  - Expected `DeviceNotFound` errors for non-s390 machine assumptions (`ide-hd`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit`, `usb-host`).

- **Important symbols/configuration signals**:
  - Common virtio feature knobs across devices: `packed`, `event_idx`, `indirect_desc`, `iommu_platform`, `queue_reset`, `use-started`, `use-disabled-flag`.
  - Transport-specific split is explicit: `*-pci` exposes PCI capability toggles (`disable-legacy`, `x-pcie-*`), while `*-ccw` exposes channel-subsystem IDs (`devno`, `subch_id`, `dev_id`, `max_revision`).
  - Security/memory/storage schema areas are present (LUKS, qcow2/vmdk/rbd, throttling, memory-backend types), indicating broad parser coverage requirements.

- **Dependencies / assumptions**:
  - Depends on QEMU QMP command semantics and output shape (`query-qmp-schema`, `qom-list-types`, `device-list-properties`, `query-kvm`).
  - Depends on an `s390x` QEMU build with KVM and architecture-specific device model set.
  - Libvirt tests depend on stable-enough field names/defaults for capability extraction.

- **Integration role in libvirt**:
  - Acts as a reproducible input for libvirt’s qemu capability probing logic, especially architecture-specific feature gating and device-property support detection.
  - Negative probes (`DeviceNotFound`) are also capability signals, not just failures.

- **Risks / fragility**:
  - Numeric schema IDs are opaque and version-coupled; parser logic must not rely on numeric ordering.
  - Default values and optional fields in `device-list-properties` can drift across QEMU minors, causing fixture churn.
  - Cross-arch assumptions are risky: devices missing on `s390x` are normal and must be handled gracefully.
  - Chunk is truncated (`libvirt-29` tail), so completeness of the final probe sequence cannot be inferred here.

- **Study notes**:
  - Compare `virtio-*` PCI vs CCW property sets to understand libvirt’s bus-specific XML/QEMU argument generation.
  - Treat this as a capability matrix snapshot: available QOM types + per-device properties + explicit missing devices together define what libvirt should expose.

### Chunk 3: `chunk-65ef65effdb4-00003-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.replies` (chunk `00003/00003`)

- **Purpose**
  - Test fixture data for libvirt’s QEMU capability detection on `s390x` (QEMU `8.2.0`), recording QMP command/reply payloads as deterministic input for parser/feature tests.

- **Important symbols / configuration seen in this chunk**
  - QMP transaction IDs: `libvirt-29` to `libvirt-38`, then a new sequence from `libvirt-1` onward (multiple probe phases in one file).
  - Device/property schema fragments:
    - Virtio/block-style properties (`werror`, `rerror`, `write-cache`, `discard`, `queue_reset`, `packed`, `iothread`, `drive`, etc.).
    - Memory backend QOM types: `memory-backend-file`, `memory-backend-memfd` with NUMA/policy/prealloc/hugetlb knobs.
  - Machine inventory (`query-machines`):
    - Default machine: `s390-ccw-virtio-8.2` alias `s390-ccw-virtio`.
    - `cpu-max: 248`, `hotpluggable-cpus: true`, `numa-mem-supported: false`, `acpi: false`.
  - CPU model surfaces:
    - Large `query-cpu-definitions` sets with `static`, `migration-safe`, and extensive `unavailable-features`.
    - `host`/`max` marked `migration-safe: false`.
    - `query-cpu-model-expansion` returns normalized model (`gen15a-base`) plus boolean feature props.
  - CLI schema (`query-command-line-options`) includes dense option maps for `machine`, `drive`, `chardev`, `vnc`, `fsdev`, `virtfs`, etc.

- **Dependencies**
  - Depends on QEMU QMP schema/types (`OnOffAuto`, `BlockdevOnError`, `HostMemPolicy`, link/child QOM types) and libvirt’s qemuCaps parsing logic.
  - Tied to s390x machine/cpu naming conventions (`z*`, `gen*`, `s390-ccw-virtio-*`).

- **Integration role**
  - Acts as golden input for unit/integration tests that validate:
    - Capability extraction from QMP replies,
    - CPU model/migration behavior handling,
    - Machine-default resolution,
    - Command-line option support mapping.

- **Risks / edge cases visible**
  - Explicit `DeviceNotFound` for `scsi-block`/`scsi-generic` indicates intentional incomplete device dumps; parsers must treat these as expected, not hard failures.
  - Repeated/very long option and feature lists raise brittleness risk when QEMU schema changes.
  - Two machine listings show different `default-cpu-type` (`host-s390x-cpu` vs `qemu-s390x-cpu`) across probe phases; tests must account for context-sensitive outputs.
  - Duplicate-looking parameter names (e.g., `werror` in `drive`) can expose dedup/ordering assumptions.

- **Study notes**
  - This chunk is primarily about **capability surface breadth**, not behavior execution.
  - For maintenance, track regressions in:
    - s390 machine defaults/aliasing,
    - `migration-safe` semantics for `host`/`max`,
    - CPU feature availability explosion across generations,
    - memory backend property evolution (`memfd` vs file-backed).
