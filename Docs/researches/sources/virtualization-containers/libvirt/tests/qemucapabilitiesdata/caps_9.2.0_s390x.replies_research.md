# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies/chunk-3db8b7739a31-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies/chunk-3db8b7739a31-00002-of-00003_research.md` |
| 3 | 524288-720033 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies/chunk-3db8b7739a31-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3db8b7739a31-00001-of-00003`

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies` (chunk `00001/00003`)

- **Purpose**
  - Test fixture capturing QMP request/response flow for a QEMU `9.2.0` instance on `s390x`.
  - Used by libvirt capability-detection tests to validate parsing of `query-version`, `query-target`, and especially `query-qmp-schema`.

- **Important symbols/configuration in this chunk**
  - Handshake sequence: `qmp_capabilities` -> `{}` success.
  - Version identity: `major: 9`, `minor: 2`, `micro: 0`, `package: "v9.2.0"`.
  - Target identity: `"arch": "s390x"`.
  - Large `query-qmp-schema` payload with:
    - `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin` meta-types.
    - Extensive block/migration/device/network/QOM command surface.
    - Feature annotations like `"deprecated"` and `"unstable"`.
    - s390x-relevant entries already visible (for example `query-s390x-cpu-polarization`, `CPU_POLARIZATION_CHANGE`, `s390-pv-guest` in object-add variants).

- **Dependencies**
  - Depends on QEMU QMP schema shape and naming for `9.2.0`.
  - Consumed by libvirt test code that parses `.replies` fixtures and infers capability flags.
  - Internal schema references are index-based type IDs (`"arg-type": "N"`, `"ret-type": "N"`), so parser correctness depends on full object table consistency across chunks.

- **Integration role**
  - Acts as a golden input for regression testing libvirt’s QEMU capability probing path for a specific architecture/version combination.
  - Helps ensure libvirt behavior matches real QMP exposure, including deprecated/unstable feature visibility.

- **Risks**
  - High brittleness: even minor upstream QEMU schema reorderings or feature-tag changes can break expected outputs.
  - Numeric type IDs are not semantically stable by themselves; any partial/truncated read can mislead analysis.
  - This chunk is incomplete (ends mid-definition), so capability conclusions must wait for chunks `00002` and `00003`.

- **Study notes**
  - In remaining chunks, verify:
    - Completion of type table and final schema closure.
    - Presence/absence of s390x-specific CPU, PV, migration, and machine-model details.
    - Whether libvirt test expectations rely on unstable/deprecated commands that may change between QEMU minors.
  - Track command families most likely mapped to libvirt feature flags: block jobs, migration caps/params, CPU model queries, hotplug/QOM/device ops.

### Chunk 2: `chunk-3db8b7739a31-00002-of-00003`

## CHUNK Notes: [caps_9.2.0_s390x.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies)

- **Purpose (this chunk):** Captures mid-file QMP reply fixtures for s390x/QEMU 9.2 capability probing: a large schema/type catalog, accelerator check, QOM type inventory, and per-device property introspection results.
- **Important symbols/configuration:**
  - Massive `meta-type` schema table (`enum`, `object`, `alternate`, arrays) with numeric type IDs (`450`–`796` range shown), including many feature flags (`deprecated`, `unstable`) and virtio/block/chardev/crypto/network/audio definitions.
  - `query-kvm` reply: `enabled: true`, `present: true` (KVM usable on this target in fixture).
  - `qom-list-types`: broad s390x-heavy object tree (many `s390-ccw-virtio-*` machines, `*-s390x-cpu` models, `virtio-*-ccw`, `vfio-*`, `iommufd`, `s390-pv-guest`, `tls-creds-*`, `secret_keyring`, etc.).
  - `device-list-properties` snapshots for key devices:
    - virtio block/net/scsi (`-pci` and `-ccw`) with queueing/offload/migration/iommu knobs.
    - passthrough/storage/display (`vfio-pci`, `scsi-hd`, `usb-redir`, `usb-storage`, `virtio-gpu-pci`, `virtio-gpu-device`).
  - Explicit negative probes: `DeviceNotFound` for `ide-hd`, `PIIX4_PM`, `kvm-pit`, `ICH9-LPC` (important architecture/machine absence signals on s390x).
- **Dependencies shown in chunk:**
  - QEMU QMP monitor command set (`qom-list-types`, `device-list-properties`, `query-kvm`).
  - s390x machine model family (`s390-ccw-virtio-*`, CCW bus devices) and KVM acceleration.
  - Libvirt test harness depends on exact reply structure/content for capability parsing.
- **Integration role in libvirt:**
  - Acts as golden input for `qemucapabilities` parsing tests, letting libvirt infer supported devices/properties/features for s390x and validate architecture-specific behavior (including missing x86-centric devices).
- **Risks / fragility points:**
  - Numeric schema IDs and large enum/property sets are highly version-coupled; minor QEMU updates can churn defaults/order and break fixtures.
  - `x-*` properties and `unstable` markers are intentionally non-stable across releases.
  - Deprecated fields still present (`opened`, `drive-backup`, `memory` chardev type, etc.) can create parser edge cases.
  - Negative probes must remain architecture-aware; otherwise false regressions appear when device presence differs by target.
- **Study notes:**
  - Treat this chunk as a **capability surface snapshot**, not normative API docs.
  - Group analysis by command block (`schema` → `kvm` → `qom types` → `device properties` → `errors`) to map parser expectations cleanly.
  - Compare PCI vs CCW property sets to understand libvirt’s transport/bus-specific handling on s390x.

### Chunk 3: `chunk-3db8b7739a31-00003-of-00003`

### CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_s390x.replies` (chunk `...00003-of-00003`)

- **Purpose**
  - Captured QMP/QOM reply fixture for libvirt capability detection tests on `s390x` with QEMU `9.2.0`.
  - This chunk covers late-stage capability probes: device properties, memory backend properties, machine/cpu catalogs, command-line option schema, and CPU model expansion outputs.

- **Important symbols / configuration surfaced**
  - QMP command/response IDs: `libvirt-23` through `libvirt-40`, then another probe sequence restarting at `libvirt-1` to `libvirt-5`.
  - Device property dumps for: `virtio-balloon-ccw`, `virtio-balloon-device`, `virtio-gpu-ccw`, `usb-host`, `vhost-user-fs-device`, `virtio-iommu-pci`, `virtio-blk-ccw`.
  - s390x/ccw-specific fields repeatedly appear: `dev_id`, `devno`, `subch_id`, `loadparm`, `max_revision`.
  - Common virtio feature flags/defaults repeated across devices: `indirect_desc=true`, `event_idx=true`, `queue_reset=true`, `packed=false`, `iommu_platform=false`.
  - Explicit missing device dumps are encoded as errors: `scsi-block` and `scsi-generic` return `DeviceNotFound`.
  - `qom-list-properties` includes `memory-backend-file` and `memory-backend-memfd` (memfd adds `hugetlb`, `seal`, `hugetlbsize`).
  - `query-machines` lists many `s390-ccw-virtio-*` versions; `9.2` is default.
  - `query-cpu-definitions` + `query-cpu-model-expansion` expose `host`/`max` behavior, large `unavailable-features` sets, and deprecated CPU props (`bpb`, `te`, `cte`, `csske`).
  - `query-command-line-options` snapshot includes large schemas for `machine`, `drive`, `chardev`, `vnc`, `virtfs`, etc.

- **Dependencies / coupling**
  - Depends on stable QMP/QOM schema names and property keys from the tested QEMU build.
  - Coupled to libvirt parsing logic for device capability matrices, CPU model compatibility, and command-line feature gating.
  - Architecture-specific coupling is strong (`s390-ccw-virtio`, crypto feature names, ccw device metadata).

- **Integration role in libvirt tests**
  - Acts as golden input for unit/integration tests that validate libvirt capability probing without needing live QEMU.
  - Supports regression detection when QEMU changes defaults, adds/removes properties, or shifts CPU model exposure.

- **Risks**
  - High brittleness: huge enumerations (especially CPU unavailable feature lists) can churn between QEMU builds and break fixtures.
  - Probe-session mixing risk: this chunk shows multiple command ID sequences with differing defaults (e.g., machine default CPU type seen as `host-s390x-cpu` in one sequence and `qemu-s390x-cpu` in another), which can be misread if test logic assumes one context.
  - Missing-device entries (`DeviceNotFound`) are intentional fixture content; tests must distinguish expected absence from regressions.

- **Study notes**
  - Treat this file as protocol transcript data, not hand-authored config.
  - For analysis, group by command family (`device-list-properties`, `query-machines`, `query-cpu-*`, `query-command-line-options`) rather than by raw order to reduce noise.
  - For future diffs, focus first on semantic deltas: default values, added/removed properties, and CPU migration-safety/deprecation flags.
