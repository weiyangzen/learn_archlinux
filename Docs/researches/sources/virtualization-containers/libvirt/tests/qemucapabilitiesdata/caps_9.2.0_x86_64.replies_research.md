# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies/chunk-a2f3d98f2cd0-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies/chunk-a2f3d98f2cd0-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies/chunk-a2f3d98f2cd0-00003-of-00004_research.md` |
| 4 | 786432-873623 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies/chunk-a2f3d98f2cd0-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a2f3d98f2cd0-00001-of-00004`

## CHUNK: `caps_9.2.0_x86_64.replies` (partial, 0–262144 bytes)

**File:** [sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies)

### Purpose
This chunk is a recorded QMP transcript used as test fixture data for libvirt capability probing against QEMU `v9.2.0` on `x86_64`. It captures:
1. QMP session bootstrap (`qmp_capabilities`)
2. Version/arch discovery (`query-version`, `query-target`)
3. Large `query-qmp-schema` response used to infer available commands, events, and types.

### Important symbols/configuration in this chunk
- Request IDs: `libvirt-1`..`libvirt-4` indicate deterministic command ordering in the fixture.
- Version pin: `major=9`, `minor=2`, `micro=0`, `package="v9.2.0"`.
- Target arch pin: `arch="x86_64"`.
- Schema model:
  - `meta-type` categories: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Many type refs are numeric (`"arg-type": "58"`, `"ret-type": "177"`), so parsers must resolve indirection correctly.
- Capability/compat hints appear inline via `features`, e.g. `deprecated`, `unstable`, `allow-oob`, plus per-member feature flags.

### Dependencies
- QEMU QMP schema format and semantics (command/event/type graph).
- libvirt test logic that consumes `qemucapabilitiesdata/*.replies` golden files.
- JSON stability assumptions in parser code (especially around optional/default fields and feature annotations).

### Integration role
This fixture is a compatibility contract for libvirt’s QEMU capability detection path. It validates that libvirt interprets a real schema snapshot for a specific QEMU build/arch and maps it into internal capability flags used by higher-level domain/device/migration logic.

### Risks
- High brittleness to upstream QEMU schema churn (new/removed commands, changed feature flags, renamed members).
- Numeric type identifiers reduce readability and can hide parser regressions if type-resolution logic is weak.
- Deprecated/unstable entries are present; tests may accidentally lock in behavior that should be gated.
- This is chunk `1/4`; analysis is incomplete until later chunks confirm full schema closure.

### Study notes
- Key capability domains already visible: block layer, migration, device hotplug/QOM, memory/NUMA, networking, display, security (`SEV`, `SGX`), and debug/`x-` unstable interfaces.
- Good follow-up check in later chunks: whether all referenced type IDs are defined and whether libvirt intentionally ignores unstable/deprecated surface area.

### Chunk 2: `chunk-a2f3d98f2cd0-00002-of-00004`

### Chunk Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies` (chunk `a2f3d98f2cd0-00002-of-00004`)

**Purpose**
- Captures recorded QMP replies for libvirt capability-detection tests against QEMU 9.2 on `x86_64`.
- This chunk is mostly schema/type inventory plus capability probes (`query-kvm`, `qom-list-types`, `device-list-properties`).

**Important symbols / configuration surfaced in this chunk**
- Large `query-qmp-schema` type table (numeric type IDs like `458`, `579`, `624`, etc.) defining enums/objects/alternates used by QMP.
- Object/category enums include:
  - QOM/object names (`458`) with `features: ["unstable"]` entries like `x-remote-object`, `x-vfio-user-server`.
  - Architecture enum (`504`) including `x86_64`, `aarch64`, `s390x`, etc.
  - Memory backend policy/types (`507`, `481`–`485`), NUMA/HMAT (`509`–`513`), SEV/SNP (`493`, `494`, `531`, `532`).
  - Block/image/encryption schema (`579`+, `593`+, `604`+, `738`+), including qcow2/vmdk/luks/rbd/file branches.
  - Chardev/socket/audio/input related schema (`618`+, `624`, `641`+, `693`+).
- `query-kvm` returns `enabled: true`, `present: true`.
- `qom-list-types` contains extensive x86-centric machine/device model universe (many `pc-q35-*`, `pc-i440fx-*`, CPU model variants, virtio/vhost/vfio object types).
- `device-list-properties` captured for:
  - `virtio-blk-pci`
  - `virtio-net-pci`
  - `virtio-scsi-pci`
  - `vfio-pci`
  - `scsi-hd` (response is cut mid-entry at chunk boundary)
- `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (expected for x86_64 binary).

**Dependencies and integration role**
- Depends on QEMU QMP command surface and specific build-time enabled devices/objects.
- Consumed by libvirt test code that parses replies and derives `qemuCapabilities` flags, supported devices/properties, and architecture-specific behavior.
- Works as a golden snapshot: regression signal when parser logic or expected capability mapping changes.

**Risks / fragility**
- High churn risk: many `x-*` and `unstable` fields can change across QEMU minors, causing fixture drift.
- Deprecated fields are present (e.g., deprecated enum members/properties), so parser/tests must tolerate legacy + new forms.
- Device property defaults (queue sizes, feature toggles, migration flags) are version-sensitive and can cause noisy test diffs.
- Chunk is partial; some objects/properties are truncated here, so conclusions should be merged with adjacent chunks before final mapping decisions.

**Study notes**
- Treat this as an x86_64 capability fingerprint: absence of `*-ccw`, presence of broad PCI/virtio/vfio stack, many machine-version aliases.
- For parser work, prioritize:
  - tagged unions (`tag` + `variants`)
  - `features` annotations (`deprecated`, `unstable`)
  - defaulted optional members (`default: null`) vs required fields.
- For migration/security features, cross-check `vfio-pci` migration-related props and SEV/SNP schema blocks in neighboring chunks for full coverage.

### Chunk 3: `chunk-a2f3d98f2cd0-00003-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies` (00003/00004)

### Purpose
This chunk is a **QMP/QOM capability snapshot fixture** used by libvirt tests. It records QEMU 9.2.0 x86_64 introspection replies (device properties, machine types, CPU models/features, CLI options, and expected errors) so libvirt capability parsing can be regression-tested without live QEMU probing.

### Important symbols / configuration surfaced
- **Device property probes** via `device-list-properties` for storage, chipset, USB, graphics, virtio, IOMMU, memory hotplug, and PCIe infrastructure:
  - Examples: `ide-hd`, `PIIX4_PM`, `ICH9-LPC`, `pcie-root-port`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `intel-iommu`, `amd-iommu`, `nvdimm`, `vhost-user-fs-device`.
- **Expected negative probes**:
  - `virtio-balloon-ccw` returns `DeviceNotFound` (expected on x86_64).
  - `scsi-block` / `scsi-generic` return explicit “dump not collected” errors (fixture-level absence, not necessarily runtime absence).
- **QOM class property probes**:
  - `memory-backend-file`, `memory-backend-memfd`, `none-machine`, `generic-pc-machine`, and very large `max-x86_64-cpu` feature/property surface.
- **Machine catalog** from `query-machines`:
  - Wide compatibility set (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `none`, etc.).
  - Notable defaults/aliases: `pc-i440fx-9.2` marked default (`alias: "pc"`), `pc-q35-9.2` (`alias: "q35"`).
- **CPU model metadata** from `query-cpu-definitions`:
  - Large set of versioned models and aliases with per-model `unavailable-features`.
- **Host CPU expansion** from `query-cpu-model-expansion`:
  - `host` expansion reveals concrete AMD host traits and Hyper-V/KVM toggles (`hv-*`, `migratable`, `invtsc`, etc.), including a `full` expansion with `hv-passthrough=true`.
- **Platform capability failures captured as expected data**:
  - `query-sev-capabilities` and `query-sgx-capabilities` fail due missing `/dev/sev` and `/dev/sgx_vepc`.

### Dependencies
- Depends on QEMU QMP/QOM schema and runtime introspection behavior for 9.2.0 x86_64.
- Depends on host-specific state for host CPU expansion and privileged device nodes (`/dev/sev`, `/dev/sgx_vepc`), which is why fixture encodes errors too.
- Consumed by libvirt test parsers that normalize/interpret properties, defaults, enums (`OnOffAuto`, `BlockdevOnError`, etc.), and missing-device outcomes.

### Integration role in libvirt tests
- Acts as a **golden reply corpus** for qemu capability detection logic.
- Validates that libvirt:
  - maps device/property availability correctly,
  - handles optional/missing devices robustly,
  - interprets machine defaults/aliases,
  - parses massive CPU feature sets and command-line option schemas,
  - tolerates environment-dependent negative replies.

### Risks / fragility points
- **High churn surface**: CPU feature lists and machine/version matrices change frequently across QEMU releases.
- **Host-coupled data**: host CPU expansions and `/dev/*` errors are environment-sensitive; fixture updates can cause noisy diffs.
- **Parser stress**: very large boolean-feature maps and mixed naming forms (`sse4.1`, `sse4-1`, `sse4_1`) are easy places for normalization bugs.
- **Session-boundary ambiguity**: ID sequence resets (`libvirt-51` then `libvirt-1/2`) suggest multiple concatenated probe sessions in the same source, which parsers must treat carefully.

### Study notes
- Track this file as **data-contract input**, not behavior code.
- When debugging capability regressions, compare by category (machines, CPU definitions, device properties, errors) rather than raw diff size.
- Pay extra attention to enum-like property types and alias/default machine entries, since those commonly impact domain XML translation and migration compatibility logic.

### Chunk 4: `chunk-a2f3d98f2cd0-00004-of-00004`

## CHUNK Notes: `caps_9.2.0_x86_64.replies` (tail segment)

- **Purpose**
  - This chunk is a captured QMP-reply fixture for libvirt capability tests, covering late-file replies for CPU model catalogs, CPU model expansion, and machine-type enumeration on x86_64 (QEMU 9.2 data set).

- **Important symbols / configuration observed**
  - CPU model entries use keys like `name`, `typename`, `unavailable-features`, `alias-of`, `static`, `migration-safe`, `deprecated`.
  - Large family/version matrix is present (e.g., `Skylake-*`, `Icelake-*`, `SapphireRapids-*`, `GraniteRapids-*`, `EPYC-*`, `Broadwell/Haswell/...`), with alias normalization (`*-IBRS`, `*-noTSX`, base name aliases).
  - `query-cpu-model-expansion` appears twice (`id: libvirt-3`, `id: libvirt-4`) for `type=static`, model `max`, and once with `props.migratable=false`.
  - Expanded CPU `props` are very detailed and mostly boolean; notable fields include `vendor: "AuthenticAMD"`, `model-id: "QEMU TCG CPU version 2.5+"`, many virtualization flags (`vmx-*`) disabled, many advanced ISA/security bits disabled.
  - `query-machines` (`id: libvirt-5`) lists many `pc-q35-*` and `pc-i440fx-*` machine types with `deprecated`, `cpu-max`, `default-cpu-type`, `hotpluggable-cpus`, `numa-mem-supported`, aliases (`q35`, `pc`), and default machine marker on `pc-i440fx-9.2`.

- **Dependencies / assumptions**
  - Depends on QMP schema stability and exact reply shape from the tested QEMU build.
  - Encodes behavior tied to x86_64 plus emulator/backend context (the expanded `max` model here reflects a TCG-like baseline, not host passthrough/KVM host CPU).

- **Integration role in repo/tests**
  - Acts as a golden input for libvirt `qemucapabilities` parsing and regression tests:
    - CPU model availability/deprecation/alias mapping.
    - Feature filtering for migratable CPU definitions.
    - Machine-type support matrix and default/alias handling.

- **Risks**
  - **High fixture brittleness:** tiny upstream QEMU changes (feature flags, ordering, defaults, deprecation flips, machine list growth) can break strict comparisons.
  - **Context sensitivity:** results may differ across accel/backend/build options; reusing this fixture outside matching test assumptions can mislead.
  - **Ambiguity in duplicate expansion output:** `migratable=false` expansion appears identical in this chunk; tests must avoid assuming differences unless explicitly validated elsewhere.

- **Study notes**
  - Track how libvirt consumes `alias-of` and `deprecated` for CPU model selection.
  - Compare machine `cpu-max` jumps across versions (`q35` up to 4096 in newer entries vs older 288).
  - Focus on why `max` expansion reports many modern flags as `false` despite modern model names being listed: model catalog availability and expanded active feature set are distinct concepts in this fixture.
