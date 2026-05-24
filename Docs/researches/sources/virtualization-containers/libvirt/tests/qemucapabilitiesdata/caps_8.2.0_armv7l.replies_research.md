# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies/chunk-f2f78b92fa59-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies/chunk-f2f78b92fa59-00002-of-00003_research.md` |
| 3 | 524288-661541 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies/chunk-f2f78b92fa59-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2f78b92fa59-00001-of-00003`

### CHUNK `chunk-f2f78b92fa59-00001-of-00003`  
Source: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies` (partial)

- **Purpose**
  - Captured QMP transcript fixture used by libvirt tests to emulate capability probing against QEMU.
  - This chunk shows the probe sequence and the beginning of a very large `query-qmp-schema` response for an ARM target.

- **Important symbols / configuration observed**
  - Handshake flow: `qmp_capabilities` → `query-version` → `query-target` → `query-qmp-schema`.
  - Version identity: QEMU `8.2.0`, package string `qemu-8.2.0-7.fc39`.
  - Target architecture reported by QMP: `arch: "arm"`.
  - Schema encodes command/event/type catalog with `meta-type` values (`command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`).
  - Heavy use of feature flags in schema entries: `deprecated`, `unstable`, `allow-oob`, plus command-level features like `json-cli`, `json-cli-hotplug`, `dynamic-auto-read-only`, `fdset`.
  - Type references are mostly numeric string IDs (`"arg-type": "58"`, `"ret-type": "176"`), then resolved later by object/enum definitions in the same schema.

- **Dependencies**
  - Depends on QMP JSON schema format stability for QEMU 8.2.0.
  - Consumed by libvirt’s qemu capability parsing test pipeline (fixture-driven, no live QEMU required in test).
  - Implicit dependency on architecture-specific QMP surface (ARM-specific behavior/features vs other arch fixtures).

- **Integration role in repo**
  - Acts as a golden input for regression tests of libvirt capability detection logic.
  - Validates that libvirt interprets command availability, feature flags, and schema types exactly as expected for this QEMU build/arch combination.

- **Risks / fragility**
  - Numeric schema type IDs and ordering are brittle across QEMU updates; minor schema churn can break fixture comparisons.
  - Distro-tagged package string (`fc39`) can couple tests to build provenance if over-asserted.
  - Presence of `deprecated`/`unstable` features increases churn risk and parser edge-case burden.
  - This is only chunk 1/3; conclusions about full command/type coverage are incomplete until remaining chunks are reviewed.

- **Study notes**
  - Track ARM-relevant capabilities in later chunks (e.g., GIC, migration, memory/hotplug details) and how libvirt maps them into internal capability bits.
  - Verify how parser handles:
    - `allow-oob` commands and `oob` capability exposure.
    - Deprecated command aliases (`device` vs `id`, legacy block/migration fields).
    - Unstable `x-*` commands without enabling false-positive capabilities.
  - Compare with sibling fixtures for other QEMU versions/architectures to identify which capabilities are version-gated vs arch-gated.

### Chunk 2: `chunk-f2f78b92fa59-00002-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies` (chunk `00002/00003`)

**Purpose**
- Captures serialized QMP probe replies for an `armv7l` QEMU 8.2.0 test fixture used by libvirt capability parsing.
- This chunk is mainly the mid-section of schema/type metadata plus runtime capability queries (`query-kvm`, `qom-list-types`, `device-list-properties`).

**Important symbols/configuration in this chunk**
- Large `query-qmp-schema` type table with numeric type IDs (`443`..`774`), `meta-type` categories (`object`, `enum`, `array`, `alternate`, `builtin`).
- Feature flags on members, especially `deprecated` and `unstable` markers, which libvirt must tolerate.
- Core capability enums and objects shown here include:
  - Object classes: `memory-backend-*`, `tls-creds-*`, `secret*`, `rng-*`, `cryptodev-*`, `throttle-group`, `input-linux`, `qtest`.
  - Block/image schema: `qcow2`, `vmdk`, `luks`, `rbd`, encryption/layout/preallocation enums.
  - Topology/NUMA/cache structures and CPU/state enums.
- `query-kvm` reply: `"enabled": false, "present": false` (important accelerator state for this fixture).
- `qom-list-types` reply: very large type inventory with parent relationships (machine types, buses, devices, object backends).
- `device-list-properties` shown for `virtio-blk-pci`, `virtio-net-pci`, and start of `virtio-scsi-pci`, including many defaults and transport/feature toggles.

**Dependencies**
- Depends on QEMU QMP command semantics and naming stability (`query-qmp-schema`, `query-kvm`, `qom-list-types`, `device-list-properties`).
- Consumed by libvirt test logic that parses these replies into internal capability models for device support and XML/QEMU translation decisions.

**Integration role**
- Serves as a golden-input snapshot for regression testing libvirt’s QEMU capability detection on ARMv7 userspace.
- Bridges raw QMP introspection to higher-level libvirt feature gates (virtio options, object support, accel assumptions, backend/property availability).

**Risks / fragility**
- Numeric schema IDs are opaque and version-coupled; parser assumptions tied to IDs are brittle.
- `deprecated`/`unstable` fields can change or disappear across QEMU releases.
- Extremely long `qom-list-types` / property dumps increase fixture churn and review noise.
- This chunk is partial (middle of file + truncated tail), so full command coverage must be confirmed against other chunks.

**Study notes**
- Cross-check with chunk `00001`/`00003` to reconstruct full QMP exchange order and final `virtio-scsi-pci` property set.
- Focus analysis on semantic anchors (command names, member names, defaults, enums) rather than numeric type IDs.
- For future diffs, prioritize changes in:
  - accelerator state (`query-kvm`),
  - device property defaults for virtio classes,
  - presence/removal of object classes in `qom-list-types`,
  - enum/value changes tied to encryption, networking, and memory backends.

### Chunk 3: `chunk-f2f78b92fa59-00003-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_armv7l.replies` (CHUNK `f2f78b92fa59-00003-of-00003`)

- **Purpose**: Snapshot of QMP reply fixtures used by libvirt capability tests for QEMU `8.2.0` on `armv7l`, focused on late-stage capability probing (`libvirt-9` through `libvirt-44` in this chunk).
- **What this chunk contains**: `device-list-properties`, `qom-list-properties`, `query-machines`, `query-cpu-definitions`, `query-command-line-options`, `query-gic-capabilities`, and `query-cpu-model-expansion` responses.

- **Important symbols/configuration**:
  - **Device availability and absences**:
    - Present: `vfio-pci`, `virtio-gpu-pci`/`virtio-gpu-device`, `virtio-balloon-pci`/`virtio-balloon-device`, `virtio-mem-pci`, `virtio-iommu-pci`, `pcie-root-port`, `nvdimm`, `usb-host`, `usb-storage`, `usb-redir`, `vhost-user-fs-device`, `VGA`.
    - Not found: `virtio-net-ccw`, `virtio-scsi-ccw`, `virtio-balloon-ccw`, `PIIX4_PM`, `ICH9-LPC`, `kvm-pit` (consistent with non-s390/non-x86 ARM context).
    - Special error for `scsi-block`/`scsi-generic`: “device dump was not collected” (fixture collection gap, not necessarily true runtime absence).
  - **Virtio feature surface**: Repeated properties like `disable-legacy`, `disable-modern`, `event_idx`, `packed`, `queue_reset`, `any_layout`, `indirect_desc`, `iommu_platform`, `x-disable-legacy-check`, showing what libvirt can gate for XML/QEMU arg generation.
  - **Machine model landscape**:
    - Large ARM board list plus `virt-*` versions through `virt-8.2` (`alias: virt`).
    - `virt-8.2-machine` exposes knobs for `acpi`, `gic-version`, `iommu` (`none|smmuv3`), `secure` (TrustZone), `virtualization`, `highmem*`, `nvdimm`, `mte`, flash backends.
  - **CPU capability surface**:
    - CPU definitions include many ARM cores and `max`.
    - `host` CPU model expansion fails with `The CPU type 'host' requires KVM` (for both plain and passthrough props).
  - **Interrupt controller capabilities**:
    - `query-gic-capabilities`: emulated GICv2/v3 available, `kernel: false` for both.

- **Dependencies**:
  - Tied to QEMU QMP schema/command outputs and property naming.
  - Consumed by libvirt test logic that parses capability fixtures (`qemucapabilitiesdata`) and maps them into capability bits/behavior.

- **Integration role in libvirt tests**:
  - Acts as a deterministic golden input for ARM capability detection paths: machine selection, device feature toggles, CPU model handling, IOMMU/GIC support, and command-line option support introspection.
  - Validates architecture-specific branching (ARM vs x86/s390) via expected `DeviceNotFound` responses.

- **Risks / fragility**:
  - Fixture drift risk when QEMU changes property defaults/order/names.
  - Misinterpreting “not collected” as “unsupported” can bias capability logic/tests.
  - Sentinel defaults (`4294967295`, `18446744073709551615`) require careful treatment as “unset/max”, not literal operational settings.
  - `host` CPU expansion error path is environment-sensitive (depends on KVM availability assumptions in tests).

- **Study notes**:
  - Track capability inference by command ID groups (`libvirt-12..31` devices, `37` machines, `38/39` machine QOM props, `40` CPU defs, `41` CLI options, `42` GIC, `43/44` host CPU failure).
  - For ARM virt machines, focus on interplay of `acpi`, `gic-version`, `iommu=smmuv3`, `highmem*`, and virtio `iommu_platform` flags.
  - Distinguish transport-specific devices (`*-pci`, `*-device`, missing `*-ccw`) when mapping libvirt XML models to backend support.
