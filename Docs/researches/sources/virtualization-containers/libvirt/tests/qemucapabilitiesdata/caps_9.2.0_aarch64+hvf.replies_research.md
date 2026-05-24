# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies/chunk-b9e24cec66ae-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies/chunk-b9e24cec66ae-00002-of-00003_research.md` |
| 3 | 524288-675134 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies/chunk-b9e24cec66ae-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b9e24cec66ae-00001-of-00003`

## CHUNK Notes: `caps_9.2.0_aarch64+hvf.replies` (part 1/3)

### Purpose
This chunk is a recorded QMP conversation fixture for libvirt capability detection tests.  
It captures early handshake plus a very large `query-qmp-schema` response for a QEMU `9.2.2` target with `arch: aarch64` (HVF variant per filename).

### Important Symbols / Configuration
- Initial protocol flow:
  - `qmp_capabilities` (`id: libvirt-1`) → empty success return.
  - `query-version` (`id: libvirt-2`) → `qemu.major=9, minor=2, micro=2`.
  - `query-target` (`id: libvirt-3`) → `arch: aarch64`.
  - `query-qmp-schema` (`id: libvirt-4`) → full command/event/type graph.
- Schema structure is dense and typed by numeric string IDs (`"1"`, `"58"`, etc.), with:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Feature flags like `deprecated`, `unstable`, and command-level `allow-oob`.
- Capability-relevant surfaces visible in this chunk include:
  - Block layer/job APIs (`blockdev-*`, `query-block*`, bitmap ops).
  - Migration stack (`migrate*`, migration params/caps/events).
  - Device/object model (`device_add/del`, `object-add/del`, `qom-*`).
  - Arch/platform probes (`query-gic-capabilities`, CPU/model/machine queries).

### Dependencies
- Depends on QEMU’s exact QMP schema output format for 9.2.0/9.2.2 line.
- Consumed by libvirt test code under `tests/qemucapabilitiesdata` and related parsers that infer supported capabilities from schema presence/flags.
- Implicit dependency on stable fixture ordering/IDs in this replies file format.

### Integration Role
- Acts as deterministic input for offline capability parsing tests (no live QEMU needed).
- Helps libvirt map QMP schema presence/feature annotations to internal capability bits for the `aarch64+hvf` matrix entry.

### Risks / Fragility
- Numeric type IDs are schema-internal and version-specific; parser logic must not over-assume ID stability across QEMU versions.
- `deprecated`/`unstable` tags can cause regressions if tests treat mere presence as production-safe support.
- This is only chunk 1/3; conclusions about full capability set are incomplete until remaining chunks (and any trailing command replies) are reviewed.
- Fixture drift risk: minor QEMU updates can change schema members/order and break strict comparisons.

### Study Notes
- In remaining chunks, verify:
  - Tail of `query-qmp-schema` and any post-schema commands/responses.
  - Whether accelerator-specific behavior (HVF vs KVM) is encoded only indirectly via command availability or via later concrete query returns.
  - Which capabilities libvirt actually derives from schema presence vs explicit runtime values.

### Chunk 2: `chunk-b9e24cec66ae-00002-of-00003`

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies` (chunk `b9e24cec66ae-00002-of-00003`)

- **Purpose**
  - Mid-file QMP fixture content for libvirt capability tests against a QEMU 9.2.0 `aarch64+hvf` environment.
  - Captures both schema metadata (many QAPI type definitions) and concrete probe replies (`query-kvm`, `qom-list-types`, `device-list-properties`).

- **Important symbols / configuration in this chunk**
  - Large QAPI schema block with numeric type IDs (`466`..`796`), `meta-type` variants (`object`, `enum`, `array`, `alternate`, `builtin`), and feature flags like `deprecated` / `unstable`.
  - Capability-relevant enums/objects include memory policy (`507`), arch enum (`504`), queue selectors (`676`), insert position (`677`), many block encryption/image format types (`712`+ range), and char/audio/backend config types.
  - `query-kvm` result: `enabled: false`, `present: false` (important for accel detection on this host profile).
  - `qom-list-types` includes `hvf-accel` and very large device/machine type inventory.
  - `device-list-properties` probes:
    - `virtio-blk-pci`, `virtio-net-pci`, `virtio-scsi-pci`: extensive property sets (PCIe toggles, modern/legacy mode, queue sizing, iommu, packed ring, iothread linkage, backend linkage).
    - `virtio-net-ccw` / `virtio-scsi-ccw`: `DeviceNotFound` (expected on non-s390x style environments).
    - `scsi-hd`: classic block/scsi property model (error policies, geometry, block sizes, cache, unmap/write-zero controls).

- **Dependencies**
  - Depends on QEMU QMP interfaces: schema introspection + QOM type listing + device property introspection.
  - Consumed by libvirt test parsers that translate raw QMP replies into capability flags and compatibility behavior.

- **Integration role**
  - Acts as a golden reply fixture for regression tests in libvirt’s QEMU capability detection pipeline.
  - This chunk specifically validates:
    - accel profile distinction (`hvf` present, `kvm` absent),
    - architecture/device-scope filtering (missing `*-ccw` devices),
    - virtio PCI feature/property availability surface for this build.

- **Risks / fragility**
  - Numeric schema type IDs are opaque and can churn across QEMU versions.
  - `deprecated`/`unstable` fields may disappear or change semantics, causing fixture drift.
  - Huge `qom-list-types` inventory is build-option and target dependent; minor packaging changes can break strict fixture matching.
  - Chunk is partial; some type references and the tail of `scsi-hd` properties are incomplete here.

- **Study notes**
  - For capability mapping, prioritize semantic signals over raw list size:
    - accel: `query-kvm` + presence of `hvf-accel`,
    - transport/arch scope: `DeviceNotFound` for ccw classes,
    - virtio maturity: `packed`, `event_idx`, `iommu_platform`, queue controls, iothread mappings.
  - Cross-check final conclusions with chunks `00001` and `00003` to resolve unresolved type references and full command coverage.

### Chunk 3: `chunk-b9e24cec66ae-00003-of-00003`

## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.replies` (chunk `b9e24cec66ae-00003-of-00003`)

### Purpose
This chunk is a **QMP reply fixture** used by libvirt capability-detection tests for **QEMU 9.2.0 on aarch64+HVF**. It encodes what devices/properties/machines/options are visible so libvirt can derive feature flags deterministically.

### Important symbols and configuration surfaced
- **Device property probes (`device-list-properties`)** for:
  - Storage: `ide-hd`, `usb-storage`, `nvdimm`
  - GPU: `VGA`, `virtio-gpu-pci`, `virtio-gpu-device`
  - Memory/virtio: `virtio-balloon-pci`, `virtio-balloon-device`
  - PCI fabric: `pcie-root-port`, `virtio-iommu-pci`
  - USB passthrough: `usb-host`
- **Negative capability signals** (explicitly absent/not collected):
  - `PIIX4_PM`, `kvm-pit`, `ICH9-LPC`, `virtio-balloon-ccw` => `DeviceNotFound`
  - `scsi-block`, `scsi-generic` => “device dump was not collected…”
- **QOM property probes (`qom-list-properties`)**:
  - `memory-backend-file` (NUMA policy, prealloc, sharing, mem-path)
  - `max-arm-cpu` (ARM CPU feature surface, PMU/PAUTH/SVE-related knobs)
  - `virt-9.2-machine` and `none-machine` (machine-level config keys: ACPI, GIC, IOMMU, NVDIMM, DTB/kernel/initrd, secure/virtualization/mte)
- **Machine inventory (`query-machines`)**:
  - Many ARM boards + versioned `virt-*` machines.
  - `virt-9.2` present with alias `virt`; many older `virt-*` entries marked deprecated.
- **CPU model inventory (`query-cpu-definitions`)**:
  - ARM model set includes `host`, `max`, Cortex/Neoverse families, legacy ARM cores.
- **Command-line option schema (`query-command-line-options`)**:
  - Rich option metadata for `machine`, `drive`, `chardev`, `vnc`, `fsdev/virtfs`, etc.
- **Interrupt controller capabilities (`query-gic-capabilities`)**:
  - Emulated GICv2/v3 available; kernel-assisted mode not available (`kernel: false`).
- **CPU expansion behavior**:
  - `query-cpu-model-expansion` for `host` fails: **“requires KVM”** (expected on HVF context).

### Dependencies
- Depends on QEMU QMP/QOM introspection command outputs and type names.
- Consumed by libvirt’s qemu capabilities parsing/test harness under `tests/qemucapabilitiesdata`.
- Semantics are accelerator-specific (`hvf` vs `kvm`) and architecture-specific (`aarch64`).

### Integration role in libvirt
- Acts as a golden snapshot for capability parsing logic:
  - Detects which devices/properties libvirt may expose in domain XML generation.
  - Verifies fallback/error-path handling for missing devices and unsupported CPU expansion.
  - Anchors machine/cpu selection logic for aarch64 HVF environments.

### Risks and fragility
- **High churn risk**: property names/defaults/types in QEMU can change between minor versions, breaking fixture-based assertions.
- **Coverage gap**: “not collected” tuples for `scsi-block/scsi-generic` reduce confidence in related capability inference.
- **Accelerator mismatch risk**: host CPU expansion failure is expected here; logic must not accidentally treat it as generic aarch64 failure.
- **Ordering/duplication noise**: chunk shows repeated command blocks (`libvirt-1..4` reappearing), so parsers/tests must rely on semantics, not naive unique-id assumptions.

### Study notes
- Compare with sibling fixtures for `aarch64+kvm` to isolate HVF-specific deltas (especially CPU expansion and GIC/kernel fields).
- Track machine-level flags (`acpi`, `iommu`, `highmem*`, `gic-version`, `nvdimm`) since these strongly influence domain feature gating.
- Prioritize understanding how libvirt maps `DeviceNotFound` vs “not collected” into capability booleans; those are distinct signals in this dataset.
