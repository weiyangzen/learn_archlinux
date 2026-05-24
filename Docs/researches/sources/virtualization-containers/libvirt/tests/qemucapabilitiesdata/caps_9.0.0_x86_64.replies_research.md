# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies/chunk-9ba06479c79d-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies/chunk-9ba06479c79d-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies/chunk-9ba06479c79d-00003-of-00004_research.md` |
| 4 | 786432-842155 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies/chunk-9ba06479c79d-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9ba06479c79d-00001-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (chunk 1/4)

**Purpose**
- Test fixture capturing a QMP conversation and schema snapshot for **QEMU 9.0.0** on **x86_64**.
- Likely used by libvirt capability-detection tests to validate parsing and feature gating against a fixed, reproducible reply set.

**Important symbols / configuration**
- Handshake flow: `qmp_capabilities` → `query-version` → `query-target` → `query-qmp-schema`.
- Version pin in data: `major=9, minor=0, micro=0`, package `v9.0.0`, arch `x86_64`.
- Schema entries use compact typed indirection (`arg-type`, `ret-type` numeric IDs) plus `meta-type` (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`).
- Feature annotations are critical: `deprecated`, `unstable`, and `allow-oob` (e.g., for migration/yank-related commands).

**Dependencies**
- Depends on QMP JSON schema conventions and QEMU’s command/event/type model.
- Consumed by libvirt test code under `qemucapabilitiesdata` (capability parser / probe emulation).

**Integration role**
- Acts as a “golden” capability source so libvirt can test behavior without launching real QEMU.
- Supports regression coverage for command availability, migration/block feature flags, and API evolution handling.

**Risks**
- Highly brittle to upstream schema/order changes between QEMU releases.
- Numeric type-ID graph is dense; parser bugs can mis-map `arg-type`/`ret-type`.
- Mixed stable/unstable/deprecated APIs increase false positives if tests don’t separate policy from presence.

**Study notes**
- This chunk is only a partial file view (1/4); type definitions are truncated mid-enum (`name: "436"`).
- Next chunks should be used to complete type graph resolution and confirm full command/event coverage.

### Chunk 2: `chunk-9ba06479c79d-00002-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (chunk 2/4)

### Purpose
This chunk is a captured QMP reply fixture used by libvirt capability tests for QEMU 9.0.0 on `x86_64`.  
It provides deterministic introspection output so parsers can infer supported features/devices without running live QEMU.

### Important symbols/configuration
- Large `query-qmp-schema` type table (numeric type IDs like `443`, `456`, `643`, etc.):
  - Heavy use of `enum`, `object`, `array`, `alternate`, and tagged `variants`.
  - Many capability-bearing enums include `deprecated`/`unstable` feature flags.
  - Covers memory backends, block formats/encryption, chardev transports, audio backends, PCI topology objects, virtio/vhost metadata, and error/event schemas.
- `query-kvm` result: `enabled=true`, `present=true` (KVM is available in this fixture).
- `qom-list-types`:
  - Very broad object/device inventory for x86 machine types (`pc-q35-*`, `pc-i440fx-*`, many CPU models, virtio/vhost/vfio classes, memory backends, CXL/IOMMU objects).
- `device-list-properties` snapshots for:
  - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`, `vfio-pci`, `scsi-hd`, `ide-hd`, `PIIX4_PM`, `usb-redir`, `usb-storage` (truncated at chunk end).
- Expected negative probes:
  - `virtio-net-ccw` and `virtio-scsi-ccw` return `DeviceNotFound` (consistent with non-s390x target).

### Dependencies and integration role
- Depends on QMP protocol shape and QEMU’s runtime introspection commands (`query-kvm`, `qom-list-types`, `device-list-properties`).
- Consumed by libvirt test logic that parses these replies to build/validate `qemucapabilities` bitmaps and property support matrices.
- Works as a golden dataset: changes here reflect upstream QEMU behavior drift and can trigger parser/test updates.

### Risks
- Snapshot brittleness: minor QEMU changes (new props/defaults/order) can break strict fixture-based expectations.
- Numeric schema type IDs are opaque and hard to review manually; mapping errors are easy.
- `x-` prefixed and `unstable` fields can disappear/rename across versions.
- Deprecated fields are still present; parser must distinguish “present but legacy” from “supported for new configs”.
- Chunk is partial (ends mid `usb-storage` property list), so full context requires adjacent chunks.

### Study notes
- Pattern to track: each probe appears as `execute` + `return`/`error`; useful for parser state-machine tests.
- Capability inference often comes from:
  - existence of QOM types,
  - existence/default/type of device properties,
  - command success vs `DeviceNotFound`.
- Architecture gating is visible via missing `*-ccw` devices even when many virtio PCI variants exist.

### Chunk 3: `chunk-9ba06479c79d-00003-of-00004`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (bytes 524288–786432)

### Purpose
This chunk is a captured QMP reply fixture for libvirt capability detection against QEMU 9.0.0 on x86_64. It encodes what devices, machine properties, CPU models/features, and CLI options libvirt should see and parse during `qemuCaps` probing.

### Important symbols / configuration seen
- Sequential probe records with `execute` / `return|error` pairs and stable IDs (`libvirt-17`…`libvirt-51`, then wraps back to `libvirt-1`).
- Heavy use of:
  - `device-list-properties` (device feature matrix)
  - `qom-list-properties` (QOM object/machine properties)
  - `query-machines`, `query-cpu-definitions`, `query-command-line-options`
  - `query-cpu-model-expansion` (`static` and `full`)
- Device/property coverage includes:
  - Graphics: `VGA`, `vmware-svga`, `qxl`, `virtio-gpu-pci`, `virtio-gpu-device`
  - Memory/virtio: `virtio-balloon-pci/device`, `virtio-mem-pci`, `nvdimm`, `memory-backend-file`, `memory-backend-memfd`
  - IOMMU/chipset/root port: `intel-iommu`, `virtio-iommu-pci`, `ICH9-LPC`, `mch`, `pcie-root-port`
  - Passthrough/fs: `usb-host`, `vhost-user-fs-device`
- Machine inventory shows legacy + modern pc/q35 variants, aliases (`q35`, `pc`), default machine (`pc-i440fx-9.0`), and large `cpu-max` differences (e.g., q35 up to 4096).
- CPU expansion output exposes host-like AMD profile (`AuthenticAMD`, Ryzen 9 3900X string) and large feature flag surface (KVM/Hyper-V toggles included when `hv-passthrough=true`).

### Dependencies and interfaces
- Depends on QMP schema stability: enum names (`OnOffAuto`, `PCIELinkSpeed`, etc.), property names, and type tags (`child<>`, `link<>`, `size`, `strList`).
- Consumed by libvirt tests that compare expected capability parsing outcomes against this serialized reply stream.

### Integration role
- Acts as golden test input to validate libvirt behavior across:
  - device availability detection,
  - per-device option recognition,
  - CPU model compatibility/migration safety logic,
  - machine-type default/alias resolution,
  - feature gating for confidential compute and SGX/SEV paths.

### Risks / edge cases
- Intentional negative cases must be preserved exactly:
  - `DeviceNotFound` for absent devices (`virtio-balloon-ccw`, `scsi-*` tuple dump gap).
  - SEV/SGX capability failures (`/dev/sev` missing, SGX not enabled in KVM).
- Some errors look synthetic/inconsistent (e.g., `amd-iommu` request returning `"example-device"` in error text), which may be deliberate fixture behavior; changing them can break parser expectations.
- Duplicate/second probe sequence appears in-chunk (`libvirt-1`, `libvirt-2` reappearing), suggesting multi-phase capture; ordering matters for tests.

### Study notes
- Treat this as protocol transcript, not hand-edited config.
- When updating QEMU/libvirt versions, diff:
  1. added/removed device properties,
  2. machine defaults/aliases,
  3. CPU model `unavailable-features`,
  4. expected error signatures/messages.

### Chunk 4: `chunk-9ba06479c79d-00004-of-00004`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (chunk `00004/00004`)

- **Purpose**
  - Final segment of a QMP reply fixture used by libvirt capability tests for QEMU `9.0.0` on `x86_64`.
  - Captures expected outputs for CPU model discovery/expansion and machine-type enumeration.

- **Important symbols / configuration in this chunk**
  - CPU model entries include:
    - `name`, `typename`, `unavailable-features`, `migration-safe`, `deprecated`
    - Optional `alias-of` indirections (for example `EPYC` -> `EPYC-v1`, `Cascadelake-Server` aliases, `Broadwell-*` aliases).
  - `query-cpu-model-expansion` calls:
    - `id: libvirt-3`: static expansion of model `{name: "max"}`
    - `id: libvirt-4`: static expansion of `{name: "max", props: {migratable: false}}`
    - Returned `props` are effectively identical here, indicating no migratable-driven delta in this fixture.
  - Expanded CPU properties show a large boolean feature map plus identifiers like:
    - `vendor: "AuthenticAMD"`
    - `model-id: "QEMU TCG CPU version 2.5+"`
  - `query-machines` (`id: libvirt-5`) returns many machine types with:
    - `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`
    - aliases/defaults (`pc-q35-9.0` alias `q35`, `pc-i440fx-9.0` alias `pc`, and `is-default: true` on `pc-i440fx-9.0`).

- **Dependencies**
  - Depends on QEMU QMP schema/behavior for:
    - CPU model definitions and aliasing
    - CPU model expansion semantics
    - machine-type listing semantics
  - Consumed by libvirt test code that parses `.replies` fixtures and validates capability probing logic.

- **Integration role**
  - Provides stable expected capability data for regression tests around:
    - CPU model compatibility/migration-safe handling
    - feature masking (`unavailable-features`)
    - machine-type selection defaults and compatibility matrix across `q35`/`i440fx` versions.

- **Risks / fragility**
  - Highly version-sensitive: QEMU updates can reorder or alter feature sets, aliases, defaults, and `cpu-max` values.
  - Duplicate-looking expansions (`migratable: false` vs default) may hide future behavior changes; tests may fail noisily if QEMU starts differentiating.
  - Large boolean property maps are prone to brittle diff churn and hard-to-review regressions.

- **Study notes**
  - Treat this as golden test data, not hand-authored logic.
  - When failures occur, compare by semantic groups:
    - CPU aliases/version bumps
    - security mitigation flags (`ibpb`, `ibrs`, `stibp`, `ssbd`, etc.)
    - machine defaults (`is-default`, alias `pc`/`q35`, `cpu-max` changes).
  - For debugging, `libvirt-*` IDs in this file map each request to its expected response pair.
