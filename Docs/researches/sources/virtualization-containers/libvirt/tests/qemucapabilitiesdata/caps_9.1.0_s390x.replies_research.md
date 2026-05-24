# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.replies

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.replies`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.replies/chunk-0f6151417be9-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.replies/chunk-0f6151417be9-00002-of-00003_research.md` |
| 3 | 524288-712513 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.replies/chunk-0f6151417be9-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0f6151417be9-00001-of-00003`

## CHUNK: `caps_9.1.0_s390x.replies` (bytes `0-262144`)

### Purpose
- Test fixture data for libvirt capability probing (inferred from path `libvirt/tests/qemucapabilitiesdata`).
- Captures a QMP session transcript: capability handshake, version/target detection, then a very large `query-qmp-schema` reply.

### Important symbols / configuration observed
- Session flow:
  - `qmp_capabilities` succeeds.
  - `query-version` returns QEMU `9.1.0` (`major:9, minor:1, micro:0`, package `v9.1.0`).
  - `query-target` returns `arch: s390x`.
- Schema content is command/event/type metadata with:
  - `meta-type`: `command`, `event`, `object`, `enum`, `array`, `alternate`, `builtin`.
  - Extensive feature flags such as `deprecated`, `unstable`, `allow-oob`, `json-cli`.
- s390x-relevant entries are present, e.g.:
  - `query-s390x-cpu-polarization`, `CPU_POLARIZATION_CHANGE`, `set-cpu-topology` (unstable),
  - `s390-pv-guest` in `object-add` QOM variants.
- Type system uses numeric type names (`"0"`, `"1"`, …) plus builtins (`str`, `int`, `bool`, `any`).

### Dependencies
- Depends on QEMU’s QMP protocol/schema shape for version `9.1.0` on `s390x`.
- Consumed by libvirt test logic that parses these replies to derive supported capabilities and feature gates.

### Integration role
- Acts as a golden input for regression tests: libvirt can validate capability detection without launching real QEMU.
- Helps lock behavior across command availability, feature flags, enum values, and arch-specific surfaces.

### Risks / caveats
- Highly version- and arch-sensitive: even small schema drift can break fixture-based tests.
- Numeric type IDs are brittle for human review and diffing.
- `deprecated`/`unstable` markers require careful handling in capability logic to avoid false positives.
- This chunk is partial (ends mid-schema), so full type graph validation needs later chunks.

### Study notes
- When reviewing follow-up chunks, prioritize:
  - completion of the type map referenced here,
  - arch-specific deltas vs non-s390x fixtures,
  - command-feature transitions (`deprecated`/`unstable`) that may affect libvirt gating logic.

### Chunk 2: `chunk-0f6151417be9-00002-of-00003`

### CHUNK Notes — [caps_9.1.0_s390x.replies](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_s390x.replies)

- **Purpose (from this chunk)**: Captured QMP reply fixture for libvirt capability probing against QEMU 9.1.0 on `s390x`. This segment includes:
  - Large `query-qmp-schema` type graph (numbered schema nodes, enums, alternates, objects).
  - `query-kvm` result (`enabled: true`, `present: true`).
  - `qom-list-types` inventory showing available QOM classes.
  - Multiple `device-list-properties` probes for common devices, plus expected `DeviceNotFound` results for unsupported x86-centric types.

- **Important symbols / configuration surfaced**
  - Object/feature exposure via enum `457`: includes `iommufd`, `s390-pv-guest`, `thread-context`, `tls-*`, `cryptodev-*`, and unstable `x-remote-object` / `x-vfio-user-server`.
  - Strong `s390x` shape in QOM list: many `s390-ccw-virtio-*` machine types, `virtio-*-ccw`, `vfio-ccw`, `s390-pcihost`, `s390-flic-*`, `s390-skeys-*`, `s390-pv-guest`.
  - Device property matrices for `virtio-blk/net/scsi` in both PCI and CCW forms; common virtio knobs (`packed`, `event_idx`, `indirect_desc`, `iommu_platform`, queue sizing) appear across transports.
  - `vfio-pci` properties include migration and IOMMU-related toggles (`enable-migration`, dirty-page tracking flags, `iommufd` link, `vf-token`).
  - Negative probes: `ide-hd`, `PIIX4_PM`, `kvm-pit`, `ICH9-LPC` return `DeviceNotFound`, confirming non-x86 machine model expectations.

- **Dependencies**
  - Depends on QEMU QMP schema/runtime behavior for this exact build/arch.
  - Consumed by libvirt test code that parses capabilities replies and derives feature flags.
  - Implicit dependency on stable command ordering/output formatting in fixture comparison tests.

- **Integration role in libvirt**
  - Acts as a golden snapshot for s390x capability detection.
  - Validates libvirt’s translation of raw QMP/QOM/property data into domain feature support (virtio transport selection, confidential guest support, VFIO behavior, device availability gating).
  - Ensures architecture-specific exclusions (x86-only devices absent) are handled correctly.

- **Risks / fragility**
  - Numbered schema type IDs (`"457"`, `"505"`, etc.) are opaque and may churn between QEMU versions, causing fixture drift.
  - `features: ["deprecated"]` and `features: ["unstable"]` entries can change semantics across releases.
  - Property defaults/types are sensitive to backend/compiler/config options; minor QEMU changes can invalidate expected replies.
  - This is a partial chunk; cross-references to missing earlier/later schema nodes are unresolved here.

- **Study notes**
  - Compare PCI vs CCW property sets for same virtio class to understand libvirt transport normalization.
  - Track which properties are policy-relevant vs informational defaults (for stable tests).
  - Pay attention to explicit `DeviceNotFound` probes: they likely assert architecture filtering behavior, not failures.
  - Use this chunk with adjacent chunks to reconstruct full schema references before making parser assumptions.

### Chunk 3: `chunk-0f6151417be9-00003-of-00003`

### CHUNK Notes — `caps_9.1.0_s390x.replies` (part 3/3)

**Purpose**
- This chunk is a recorded QMP/QOM capability probe transcript for libvirt tests against QEMU 9.1.0 on s390x.
- It captures expected replies for device property introspection, machine/CPU discovery, CLI option discovery, and CPU model expansion.

**Important symbols/configuration surfaced**
- `device-list-properties` for s390x-relevant devices: `virtio-balloon-ccw`, `virtio-gpu-ccw`, `virtio-blk-ccw`, `virtio-iommu-pci`, `vhost-user-fs-device`, `usb-host`.
- Consistent virtio feature toggles appear across devices: `indirect_desc`, `event_idx`, `queue_reset`, `packed`, `in_order`, `iommu_platform`, `x-disable-legacy-check`.
- Backend link wiring is explicit (`virtio-backend` child types, `iothread` links, `drive` backend string for blk).
- Memory backend QOM schemas are captured for `memory-backend-file` and `memory-backend-memfd` (NUMA policy, prealloc knobs, sharing/hugetlb/seal fields).
- `query-machines` shows default machine `s390-ccw-virtio-9.1` (alias `s390-ccw-virtio`), `cpu-max: 248`, `acpi: false`, and many deprecated historical machine versions.
- `query-cpu-definitions` includes a broad s390 model matrix (`z*`, `gen15*`, `gen16*`, `host`, `max`) with `migration-safe`, `static`, and large `unavailable-features` sets.
- `query-cpu-model-expansion` for `host` and `max` exposes concrete feature maps and `deprecated-props` (`bpb`, `te`, `cte`, `csske`).
- `query-command-line-options` includes exhaustive option schemas (`machine`, `drive`, `chardev`, `vnc`, `virtfs`, `fsdev`, etc.), used for argument-level capability inference.

**Dependencies and integration role**
- Depends on QEMU QMP/QOM introspection commands and stable JSON reply shapes.
- Consumed by libvirt capability parsing tests to validate feature detection and XML-to-QEMU decision logic on s390x.
- `DeviceNotFound` entries (for `scsi-block`, `scsi-generic`) are intentional negative capability signals, not necessarily failures.

**Risks / fragility**
- Extremely version-sensitive: defaults/fields/order can change between QEMU releases and break golden-file tests.
- Duplicate-looking probe blocks (IDs reset from `libvirt-40` to `libvirt-1`) suggest multiple capture phases in one file; easy to misinterpret as contradictions.
- Notable machine default CPU-type differences appear across blocks (`host-s390x-cpu` vs `qemu-s390x-cpu`), which can cause subtle migration/capability behavior divergence if parsing assumptions are too rigid.
- Deprecated props/features are still present in expansions; downstream logic must avoid treating them as preferred capabilities.

**Study notes**
- Read this as a capability contract snapshot, not runtime behavior documentation.
- Focus on: (1) virtio feature flags, (2) machine default/deprecation metadata, (3) CPU model migration-safety and unavailable-feature filtering.
- When debugging libvirt capability regressions on s390x, compare these exact sections first: `query-machines`, `query-cpu-definitions`, `query-cpu-model-expansion`, then device property diffs.
